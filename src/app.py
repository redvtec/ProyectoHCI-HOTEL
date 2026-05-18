import os
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config['SECRET_KEY'] = 'hotel-secret-key-12345'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hotel.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

from src.infrastructure.persistence.models import db, UserModel as User, HotelModel as Hotel, RoomModel as Room, ReservationModel as Reservation
from src.infrastructure.persistence.repository import HotelRepository
from src.application.booking_service import BookingService
from src.application.notification_service import NotificationService
from src.application.concierge.agent import simulate_concierge_interaction

db.init_app(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# --- Datos Iniciales ---

def init_db():
    db.create_all()
    # Verificar si ya hay datos para evitar duplicados
    if not Hotel.query.first():
        # La Verdadera Élite de Panamá (Historia, Naturaleza y Lujo)
        h1 = Hotel(name="Sofitel Legend Casco Viejo", city="Panamá (Casco Antiguo)", description="Construido en el sitio del antiguo Club Unión. Combina el lujo francés con la vibrante historia colonial de Panamá frente al Océano Pacífico.", image_url="https://media.foodandtravel.mx/wp-content/uploads/2025/05/Sofitel-Legend-Casco-Viejo-exterior2.jpg")
        h2 = Hotel(name="Hotel La Compañía", city="Panamá (Casco Antiguo)", description="Un 'museo viviente' galardonado mundialmente. Sus alas restauradas te llevan por las épocas Colonial Francesa, Española y Americana de 1688.", image_url="https://panamacascoviejo.com/wp-content/uploads/2023/04/Hotel-La-Compania-hyatt-casco-viejo-panama-patio-internal-courtyard-768x526.jpg")
        h3 = Hotel(name="Nayara Bocas del Toro", city="Bocas del Toro (Isla Frangipani)", description="Villas sobre el agua y casas en los árboles de diseño balinés. Un paraíso eco-sostenible off-grid que redefine el lujo en el Caribe panameño.", image_url="https://nayararesorts.com/wp-content/uploads/2025/02/our-resorts-horizontal-3.jpg")
        h4 = Hotel(name="Islas Secas Reserve & Lodge", city="Chiriquí (Golfo de Chiriquí)", description="Archipiélago privado de 14 islas volcánicas vírgenes. Safari marino de ultralujo con capacidad exclusiva para solo 18 huéspedes.", image_url="https://www.vapues.com/img/destinations/18/hotels/17/islas-secas-four-bedrrom-casita-grande.jpg?id=9")
        h5 = Hotel(name="The Santa Maria, Luxury Collection", city="Panamá (Costa del Este)", description="Oasis urbano rodeado por un campo de golf campeonato diseñado por Jack Nicklaus. El pináculo del buen gusto moderno e internacional.", image_url="http://a.mktgcdn.com/p/hBmaHE1wsYi_DTt_9KYxe3yljGIK8pMi6JNq8DSCpy4/2048x1366.jpg")
        h6 = Hotel(name="American Trade Hotel", city="Panamá (Casco Antiguo)", description="Ubicado en un edificio restaurado de 1917. Punto de encuentro cultural con diseño neoclásico y pisos de mosaico original hechos a mano.", image_url="https://lirp.cdn-website.com/75019c65/dms3rep/multi/opt/ATH+evening-compressed-fp_00-1920w.jpg")
        h7 = Hotel(name="Buenaventura Golf & Beach Resort", city="Coclé (Riviera Pacífica)", description="Hacienda española de lujo rodeada de lagos y playas prístinas de arena blanca. El escape preferido de la élite panameña.", image_url="https://cache.marriott.com/content/dam/marriott-renditions/PTYKP/ptykp-exterior-0128-hor-wide.jpg?output-quality=70&interpolation=progressive-bilinear&downsize=1336px:*")
        h8 = Hotel(name="El Otro Lado - Private Retreat", city="Colón (Portobelo)", description="Retiro boutique escondido en la selva caribeña frente a las ruinas históricas de Portobelo. Arte, naturaleza y herencia de la cultura Congo.", image_url="https://static.prod.r53.tablethotels.com/media/hotels/slideshow_images_staged/large/1180318.jpg")
        h9 = Hotel(name="The Panamonte Inn & Spa", city="Chiriquí (Boquete)", description="Fundado en 1914. Un ícono histórico en las montañas que ha hospedado a realeza y celebridades. Destino gastronómico de clase mundial.", image_url="https://dynamic-media-cdn.tripadvisor.com/media/photo-o/2b/61/4d/0d/fachada-del-hotel.jpg?w=700&h=-1&s=1")
        h10 = Hotel(name="The Bristol Panama", city="Panamá (Obarrio)", description="El pionero del lujo moderno en el distrito financiero. Celebra el patrimonio panameño a través de su arte y su aclamada gastronomía local.", image_url="https://www.reiserei.com/wp-content/uploads/2016/10/IMG_7087.jpg")
        h11 = Hotel(name="Gran Oasis Azuero", city="Herrera (Chitré)", description="La insignia del interior panameño. Fusiona la exclusividad contemporánea con la cálida y rica tradición folclórica de la península de Azuero.", image_url="https://cf.bstatic.com/xdata/images/hotel/max1024x768/445559766.jpg")
        h12 = Hotel(name="Playa Blanca Beach Resort", city="Coclé (Farallón)", description="Famoso destino tropical que alberga la piscina de agua salada más grande de Centroamérica. Diversión y relajación bajo el sol.", image_url="https://image-tc.galaxy.tf/wijpeg-evhdwx25moen5zzys89flhjpr/big-pool-of-saltwater-panoramic-view.jpg")
        
        # --- NUEVAS JOYAS ESCONDIDAS (Estilo James Bond) ---
        h13 = Hotel(name="Hotel Bambito Resort", city="Chiriquí (Volcán)", description="Escondite alpino en las faldas del Volcán Barú. Un refugio de montaña ultra privado con criaderos de truchas y vistas dramáticas.", image_url="https://www.bookaris.com/images/HB/giata/13/135890/135890a_hb_s_001.jpg")
        h14 = Hotel(name="Villa Caprichosa", city="Panamá (Isla Taboga)", description="Mansión boutique de estilo renacentista escondida en la 'Isla de las Flores'. Ofrece vistas asombrosas y discreción absoluta al estilo Casino Royale.", image_url="https://dynamic-media-cdn.tripadvisor.com/media/photo-o/09/aa/4b/b3/villa-caprichosa.jpg?w=1200&h=-1&s=1")
        h15 = Hotel(name="Sweet Bocas", city="Bocas del Toro", description="Una colosal villa privada de teca suspendida sobre el Caribe. Helipuerto privado, yate a disposición y aislamiento de ultra élite.", image_url="https://solbungalowsbocas.com/wp-content/uploads/2023/04/Sweet-Bocas.jpg.webp")
        h16 = Hotel(name="Punta Caracol Acqua Lodge", city="Bocas del Toro", description="Ecolodge de diseño remoto. Despierta sobre el arrecife de coral con acceso directo al mar desde tu terraza privada, rodeado de delfines.", image_url="https://www.steppestravel.com/app/uploads/2019/06/punta-caracol-acqua-lodge-bocas-del-toro-panama.jpg")
        
        db.session.add_all([h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12, h13, h14, h15, h16])
        db.session.commit()
        
        # Habitaciones Temáticas de Ultralujo (Adecuadas a cada hotel)
        db.session.add_all([
            Room(hotel_id=h1.id, type="Suite Imperial Océano", price=650.0, capacity=2),
            Room(hotel_id=h1.id, type="Habitación Magnifique", price=350.0, capacity=2),
            Room(hotel_id=h2.id, type="Suite Colonial Española", price=450.0, capacity=2),
            Room(hotel_id=h3.id, type="Villa Sobre el Agua", price=1200.0, capacity=2),
            Room(hotel_id=h4.id, type="Casita Reserve (Isla Privada)", price=1500.0, capacity=4),
            Room(hotel_id=h5.id, type="Suite Vista al Golf", price=400.0, capacity=3),
            Room(hotel_id=h6.id, type="Cuarto Panorama Histórico", price=320.0, capacity=2),
            Room(hotel_id=h7.id, type="Villa Frente al Mar", price=850.0, capacity=6),
            Room(hotel_id=h8.id, type="Cabaña de la Selva Congo", price=500.0, capacity=3),
            Room(hotel_id=h9.id, type="Suite Pionero 1914", price=280.0, capacity=2),
            Room(hotel_id=h10.id, type="Executive Tower Suite", price=300.0, capacity=2),
            Room(hotel_id=h11.id, type="Suite Folclore Azuerense", price=250.0, capacity=4),
            Room(hotel_id=h12.id, type="Villa Frente a la Laguna", price=400.0, capacity=6),
            Room(hotel_id=h13.id, type="Chalet Alpino Bond", price=380.0, capacity=4),
            Room(hotel_id=h14.id, type="Mansión Taboga Exclusiva", price=750.0, capacity=2),
            Room(hotel_id=h15.id, type="Estate Privado (Isla Entera)", price=15000.0, capacity=10),
            Room(hotel_id=h16.id, type="Acqua Lodge Overwater", price=480.0, capacity=2)
        ])
        db.session.commit()
        
    if not User.query.filter_by(username="admin").first():
        # Admin user
        admin_user = User(username="admin", email="admin@astra.com", password=generate_password_hash("admin123"), role="admin")
        db.session.add(admin_user)
        
    if not User.query.filter_by(username="recep").first():
        # Recep user
        recep_user = User(username="recep", email="recep@astra.com", password=generate_password_hash("recep123"), role="recep")
        db.session.add(recep_user)

    if not User.query.filter_by(username="invitado").first():
        # Usuario de prueba
        test_user = User(username="invitado", email="invitado@test.com", password=generate_password_hash("1234"), role="cliente")
        db.session.add(test_user)
        
    db.session.commit()

# --- Rutas ---

@app.route('/')
def index():
    city = request.args.get('city')
    query = request.args.get('q')
    
    if query:
        hotels = HotelRepository.search(query)
    elif city:
        hotels = HotelRepository.search_by_city(city)
    else:
        hotels = HotelRepository.get_all()
        
    return render_template('index.html', hotels=hotels, current_city=city, search_query=query)

@app.route('/map')
def hotel_map():
    hotels = HotelRepository.get_all()
    return render_template('map.html', hotels=hotels)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        if User.query.filter_by(username=username).first():
            flash('El nombre de usuario ya existe.', 'danger')
        elif User.query.filter_by(email=email).first():
            flash('El correo electrónico ya está registrado.', 'danger')
        else:
            new_user = User(username=username, email=email, password=generate_password_hash(password))
            db.session.add(new_user)
            db.session.commit()
            flash('¡Cuenta creada con éxito! Ahora puedes iniciar sesión.', 'success')
            return redirect(url_for('login'))
            
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(username=request.form['username']).first()
        if user and check_password_hash(user.password, request.form['password']):
            login_user(user)
            flash('Bienvenido de nuevo!', 'success')
            return redirect(url_for('index'))
        flash('Credenciales inválidas', 'danger')
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/hotel/<int:hotel_id>')
def hotel_detail(hotel_id):
    hotel = HotelRepository.get_by_id(hotel_id)
    if not hotel: return "Not Found", 404
    return render_template('hotel_detail.html', hotel=hotel)

@app.route('/book/<int:room_id>', methods=['GET', 'POST'])
@login_required
def book(room_id):
    room = Room.query.get_or_404(room_id)
    hotel = room.hotel
    if request.method == 'POST':
        check_in = datetime.strptime(request.form['check_in'], '%Y-%m-%d')
        check_out = datetime.strptime(request.form['check_out'], '%Y-%m-%d')
        
        if check_out <= check_in:
            flash('La fecha de salida debe ser después de la entrada.', 'danger')
            return render_template('booking.html', room=room, hotel=hotel)
            
        days = (check_out - check_in).days
        total = days * room.price
        
        # Reducir carga de memoria: Confirmación intermedia
        return render_template('confirm_payment.html', room=room, check_in=check_in, check_out=check_out, total=total)

    return render_template('booking.html', room=room, hotel=hotel)

@app.route('/confirm_booking', methods=['POST'])
@login_required
def confirm_booking():
    room_id = request.form['room_id']
    check_in = datetime.strptime(request.form['check_in'], '%Y-%m-%d %H:%M:%S')
    check_out = datetime.strptime(request.form['check_out'], '%Y-%m-%d %H:%M:%S')
    total = float(request.form['total'])
    
    new_res = BookingService.create_reservation(
        user_id=current_user.id, 
        room_id=room_id, 
        check_in=check_in, 
        check_out=check_out, 
        total_price=total
    )
    
    # Notificación (Módulo 6)
    NotificationService.send(current_user.email, f"Su reserva #{new_res.id} ha sido confirmada para las fechas {check_in.date()} a {check_out.date()}.")
    
    flash('¡Reserva confirmada con éxito!', 'success')
    return redirect(url_for('success', res_id=new_res.id))

@app.route('/success/<int:res_id>')
@login_required
def success(res_id):
    res = Reservation.query.get_or_404(res_id)
    return render_template('success.html', reservation=res)

@app.route('/dashboard')
@login_required
def dashboard():
    res = Reservation.query.filter_by(user_id=current_user.id).all()
    return render_template('dashboard.html', reservations=res)

@app.route('/cancel/<int:res_id>')
@login_required
def cancel(res_id):
    success = BookingService.cancel_reservation(res_id, current_user.id, current_user.role)
    if success:
        NotificationService.send(current_user.email, f"Su reserva #{res_id} ha sido cancelada.")
        flash(f'La reserva #{res_id} ha sido cancelada con éxito.', 'info')
    else:
        flash('No se pudo cancelar la reserva.', 'danger')
    return redirect(url_for('dashboard'))

@app.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    if request.method == 'POST':
        current_user.email = request.form['email']
        if request.form['password']:
            current_user.password = generate_password_hash(request.form['password'])
        db.session.commit()
        flash('Perfil actualizado correctamente.', 'success')
        return redirect(url_for('profile'))
    return render_template('profile.html')

# --- Admin / Management Routes ---

@app.route('/admin')
@login_required
def admin_panel():
    if current_user.role not in ['admin', 'recep']:
        flash('Acceso denegado.', 'danger')
        return redirect(url_for('index'))
    hotels = Hotel.query.all()
    reservations = Reservation.query.order_by(Reservation.id.desc()).all()
    users = User.query.all()
    total_revenue = sum(r.total_price for r in reservations if r.status == 'confirmada')
    return render_template('admin_panel.html', hotels=hotels, reservations=reservations, users=users, total_revenue=total_revenue)

@app.route('/admin/add_hotel', methods=['GET', 'POST'])
@login_required
def add_hotel():
    if current_user.role not in ['admin', 'recep']:
        return redirect(url_for('index'))
    if request.method == 'POST':
        name = request.form['name']
        city = request.form['city']
        desc = request.form['description']
        img = request.form['image_url']
        new_hotel = Hotel(name=name, city=city, description=desc, image_url=img)
        db.session.add(new_hotel)
        db.session.commit()
        flash('Hotel agregado con éxito.', 'success')
        return redirect(url_for('admin_panel'))
    return render_template('add_hotel.html')

@app.route('/admin/hotel/<int:hotel_id>/add_room', methods=['GET', 'POST'])
@login_required
def add_room(hotel_id):
    if current_user.role not in ['admin', 'recep']:
        return redirect(url_for('index'))
    hotel = Hotel.query.get_or_404(hotel_id)
    if request.method == 'POST':
        room_type = request.form['type']
        price = float(request.form['price'])
        cap = int(request.form['capacity'])
        new_room = Room(hotel_id=hotel_id, type=room_type, price=price, capacity=cap)
        db.session.add(new_room)
        db.session.commit()
        flash('Habitación agregada con éxito.', 'success')
        return redirect(url_for('admin_panel'))
    return render_template('add_room.html', hotel=hotel)

@app.route('/admin/notifications')
@login_required
def view_notifications():
    if current_user.role not in ['admin', 'recep']:
        return redirect(url_for('index'))
    return render_template('notifications_log.html', logs=NotificationService.get_logs())

# --- Rutas del Agente IA ---

@app.route('/api/chat', methods=['POST'])
def chat_api():
    user_msg = request.json.get('message', '')
    user_id = current_user.id if current_user.is_authenticated else 0
    try:
        respuesta = simulate_concierge_interaction(user_msg, user_id)
        return jsonify({'response': respuesta})
    except Exception as e:
        return jsonify({'response': 'El sistema Concierge está temporalmente ocupado. Por favor intente más tarde.'}), 500

if __name__ == '__main__':
    with app.app_context():
        init_db()
    app.run(debug=True, port=5000)
