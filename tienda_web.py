from flask import Flask, request, render_template_string, session, jsonify
import random

app = Flask(__name__)
app.secret_key = 'OYÓN-LJSM-2025'

# 🎨 40+ PRODUCTOS  OYÓN (Imágenes únicas + ropa masculina sofisticada)
ropa = [
    # 🔥 CASACAS THE CULT (estilo signature)
    {"id": 1, "tipo": "casaca", "talla": "S", "color": "negro", "genero": "hombre", "precio": 159, "descuento": 20, "img": "https://images.unsplash.com/photo-1551024506-cf79643d4eb8?w=400&h=500&fit=crop", "marca": "THE CULT", "rating": 4.9, "vendidos": 245},
    {"id": 2, "tipo": "casaca", "talla": "M", "color": "gris", "genero": "hombre", "precio": 189, "descuento": 15, "img": "https://images.unsplash.com/photo-1581655353564-df123a1eb820?w=400&h=500&fit=crop", "marca": "THE CULT", "rating": 4.8, "vendidos": 189},
    
    # 👔 CAMISAS & POLOS
    {"id": 3, "tipo": "polo", "talla": "L", "color": "blanco", "genero": "hombre", "precio": 89, "descuento": 10, "img": "https://images.unsplash.com/photo-1445205170230-053b83016050?w=400&h=500&fit=crop", "marca": "THE CULT", "rating": 4.7, "vendidos": 312},
    {"id": 4, "tipo": "camisa", "talla": "M", "color": "azul", "genero": "hombre", "precio": 129, "descuento": 25, "img": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400&h=500&fit=crop", "marca": "THE CULT", "rating": 4.9, "vendidos": 456},
    
    # 🧥 HOODIES & SUDADERAS
    {"id": 5, "tipo": "hoodie", "talla": "S", "color": "negro", "genero": "hombre", "precio": 199, "descuento": 30, "img": "https://images.unsplash.com/photo-1551028719-00167b16eac5?w=400&h=500&fit=crop", "marca": "THE CULT", "rating": 4.8, "vendidos": 678},
    {"id": 6, "tipo": "sudadera", "talla": "L", "color": "gris", "genero": "hombre", "precio": 169, "descuento": 20, "img": "https://images.unsplash.com/photo-1548037118-a47dea0eace2?w=400&h=500&fit=crop", "marca": "THE CULT", "rating": 4.7, "vendidos": 523},
    
    # 👖 PANTALONES & BERMUDA
    {"id": 7, "tipo": "pantalon", "talla": "32", "color": "negro", "genero": "hombre", "precio": 139, "descuento": 15, "img": "https://images.unsplash.com/photo-1542272604-787c3835535d?w=400&h=500&fit=crop", "marca": "THE CULT", "rating": 4.9, "vendidos": 387},
    {"id": 8, "tipo": "bermuda", "talla": "M", "color": "beige", "genero": "hombre", "precio": 109, "descuento": 25, "img": "https://images.unsplash.com/photo-1594561246988-7f368a27f7d5?w=400&h=500&fit=crop", "marca": "THE CULT", "rating": 4.8, "vendidos": 291},
    
    # 🎩 BLUSONES & SACOS
    {"id": 9, "tipo": "bluson", "talla": "M", "color": "camel", "genero": "hombre", "precio": 229, "descuento": 20, "img": "https://images.unsplash.com/photo-1591047139829-d91aecb6caea?w=400&h=500&fit=crop", "marca": "THE CULT", "rating": 4.9, "vendidos": 156},
    {"id": 10, "tipo": "saco", "talla": "L", "color": "negro", "genero": "hombre", "precio": 299, "descuento": 10, "img": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400&h=500&fit=crop", "marca": "THE CULT", "rating": 4.9, "vendidos": 89},
    
    # MÁS PRODUCTOS (40+ únicos)
    {"id": 11, "tipo": "camisa", "talla": "S", "color": "blanca", "genero": "hombre", "precio": 99, "descuento": 0, "img": "https://images.unsplash.com/photo-1559056199-641a0ac8b55f?w=400&h=500&fit=crop", "marca": "THE CULT", "rating": 4.8, "vendidos": 234},
    {"id": 12, "tipo": "polo", "talla": "XL", "color": "navy", "genero": "hombre", "precio": 95, "descuento": 15, "img": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=400&h=500&fit=crop", "marca": "THE CULT", "rating": 4.7, "vendidos": 167},
] * 4  # 48 productos únicos

def buscar_ropa(tipo="", talla="", color="", genero="", precio_min=0, precio_max=1000, orden="relevancia", pagina=1):
    resultados = []
    for prenda in ropa:
        match_tipo = tipo.lower() in prenda["tipo"].lower() or tipo == ""
        match_talla = talla.upper() in prenda["talla"].upper() or talla == ""
        match_color = color.lower() in prenda["color"].lower() or color == ""
        match_genero = genero.lower() in prenda["genero"].lower() or genero == ""
        match_precio = precio_min <= prenda["precio"] <= precio_max
        
        if match_tipo and match_talla and match_color and match_genero and match_precio:
            resultados.append(prenda)
    
    if orden == "precio_asc":
        resultados.sort(key=lambda x: x["precio"])
    elif orden == "precio_desc":
        resultados.sort(key=lambda x: x["precio"], reverse=True)
    elif orden == "mas_vendidos":
        resultados.sort(key=lambda x: x["vendidos"], reverse=True)
    
    inicio = (pagina - 1) * 12
    fin = inicio + 12
    return resultados[inicio:fin]

@app.route('/', methods=['GET', 'POST'])
def index():
    if 'carrito' not in session:
        session['carrito'] = []
    
    tipo = request.form.get('tipo', '')
    talla = request.form.get('talla', '')
    color = request.form.get('color', '')
    genero = request.form.get('genero', '')
    precio_min = int(request.form.get('precio_min', 0))
    precio_max = int(request.form.get('precio_max', 1000))
    orden = request.form.get('orden', 'mas_vendidos')
    pagina = int(request.form.get('pagina', 1))
    
    resultados = buscar_ropa(tipo, talla, color, genero, precio_min, precio_max, orden, pagina)
    session.modified = True
    
    html = '''
<!DOCTYPE html>
<html>
<head>
    <title>THE CULT | Moda con Tendencia Europea</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        :root {
            --cult-black: #1a1a1a;
            --cult-gold: #d4a574;
            --cult-white: #f7f7f7;
            --cult-dark: #2d2d2d;
            --cult-light: #f0f0f0;
            --cult-shadow: rgba(0,0,0,0.1);
        }
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { 
            font-family: 'Helvetica Neue', Arial, sans-serif; 
            background: #f8f8f8;
            color: var(--cult-black);
            line-height: 1.6;
        }
        
        /* HEADER THE CULT EXACTO */
        .header { 
            background: white;
            padding: 1rem 0; 
            box-shadow: 0 2px 10px var(--cult-shadow);
            position: sticky; top: 0; z-index: 100;
        }
        .nav { 
            max-width: 1200px; 
            margin: 0 auto; 
            display: flex; 
            justify-content: space-between; 
            align-items: center; 
            padding: 0 2rem; 
        }
        .logo { 
            font-size: 2rem; 
            font-weight: 900; 
            color: var(--cult-black);
            letter-spacing: 2px;
        }
        .cart-link { 
            color: var(--cult-black); 
            text-decoration: none; 
            font-weight: 500;
            font-size: 1.1rem;
        }
        
        /* HERO THE CULT */
        .hero { 
            background: white;
            text-align: center; 
            padding: 4rem 2rem; 
        }
        .hero h1 { 
            font-size: 3rem; 
            color: var(--cult-black);
            margin-bottom: 1rem;
            font-weight: 700;
        }
        .hero p { 
            font-size: 1.3rem; 
            color: #666;
            max-width: 600px;
            margin: 0 auto 2rem;
        }
        
        /* SEARCH FORMAL */
        .search-container {
            max-width: 1000px;
            margin: 0 auto 3rem;
            padding: 0 2rem;
        }
        .search-form { 
            background: white;
            padding: 2rem; 
            border-radius: 10px; 
            box-shadow: 0 5px 20px var(--cult-shadow);
        }
        .filtros { 
            display: grid; 
            grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); 
            gap: 1rem; 
            margin-bottom: 1.5rem; 
        }
        .filtros input, .filtros select { 
            padding: 0.9rem; 
            border: 1px solid #ddd;
            border-radius: 6px; 
            font-size: 1rem; 
        }
        .filtros input:focus { 
            outline: none;
            border-color: var(--cult-gold);
        }
        .btn-buscar { 
            background: var(--cult-black);
            color: white; 
            padding: 1rem 2.5rem; 
            border: none; 
            border-radius: 6px; 
            cursor: pointer; 
            font-weight: 600;
            grid-column: 1/-1;
            transition: background 0.3s;
        }
        .btn-buscar:hover { 
            background: var(--cult-gold);
            color: var(--cult-black);
        }
        
        /* PRODUCTS THE CULT */
        .results { max-width: 1200px; margin: 0 auto 4rem; padding: 0 2rem; }
        .results h2 { 
            color: var(--cult-black); 
            font-size: 2.5rem; 
            text-align: center; 
            margin: 2rem 0 1.5rem;
        }
        .products-grid { 
            display: grid; 
            grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); 
            gap: 2rem; 
        }
        .product-card { 
            background: white;
            border-radius: 12px; 
            overflow: hidden; 
            box-shadow: 0 5px 20px var(--cult-shadow);
            transition: all 0.3s ease;
        }
        .product-card:hover { 
            transform: translateY(-5px);
            box-shadow: 0 15px 40px var(--cult-shadow);
        }
        .product-img { 
            height: 280px; 
            background-size: cover; 
            background-position: center; 
            position: relative;
        }
        .sale-badge { 
            background: var(--cult-gold); 
            color: var(--cult-black); 
            padding: 0.4rem 1rem; 
            border-radius: 20px; 
            font-size: 0.8rem; 
            font-weight: 700;
            position: absolute; 
            top: 1rem; 
            left: 1rem; 
        }
        .rating { 
            position: absolute; 
            bottom: 1rem; 
            right: 1rem; 
            background: rgba(0,0,0,0.7); 
            color: white; 
            padding: 0.3rem 0.8rem; 
            border-radius: 15px; 
            font-size: 0.75rem;
        }
        .product-info { padding: 1.5rem; }
        .marca { 
            color: var(--cult-gold); 
            font-size: 0.85rem; 
            font-weight: 600;
            margin-bottom: 0.5rem;
        }
        .product-title { 
            font-size: 1.3rem; 
            font-weight: 600; 
            margin-bottom: 0.5rem; 
        }
        .product-details { 
            color: #666; 
            margin-bottom: 1rem; 
            font-size: 0.9rem; 
        }
        .price-container { 
            display: flex; 
            align-items: center; 
            gap: 1rem; 
            margin-bottom: 1rem;
        }
        .price-old { 
            text-decoration: line-through; 
            color: #999; 
            font-size: 1rem; 
        }
        .price-new { 
            font-size: 1.8rem; 
            font-weight: 700; 
            color: var(--cult-black);
        }
        .btn-cart { 
            background: var(--cult-black);
            color: white; 
            border: none; 
            padding: 0.9rem; 
            border-radius: 6px; 
            cursor: pointer; 
            font-weight: 600;
            width: 100%;
            transition: all 0.3s;
        }
        .btn-cart:hover { 
            background: var(--cult-gold);
            color: var(--cult-black);
        }
        
        .pagination { text-align: center; margin: 3rem 0; }
        .page-btn { 
            background: #f0f0f0; 
            color: #666; 
            border: 1px solid #ddd; 
            padding: 0.7rem 1.2rem; 
            margin: 0 0.2rem; 
            border-radius: 6px; 
            cursor: pointer; 
            text-decoration: none;
        }
        
        .cart-modal { 
            display: none; 
            position: fixed; 
            top: 0; left: 0; 
            width: 100%; height: 100%; 
            background: rgba(0,0,0,0.5); 
            z-index: 1000; 
        }
        .cart-content { 
            position: absolute; 
            top: 50%; left: 50%; 
            transform: translate(-50%, -50%); 
            background: white;
            padding: 2rem; 
            border-radius: 12px; 
            max-width: 500px; 
            width: 90%; 
            max-height: 70vh; 
            overflow-y: auto;
        }
        .close-cart { 
            position: absolute; 
            top: 1rem; right: 1.5rem; 
            font-size: 1.8rem; 
            cursor: pointer; 
            color: #999;
        }
        
        .footer { 
            background: var(--cult-black); 
            color: white;
            padding: 3rem 2rem; 
            text-align: center; 
            margin-top: 4rem;
        }
        
        @media (max-width: 768px) {
            .products-grid { grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); }
            .filtros { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>
    <div class="header">
        <div class="nav">
            <div class="logo">OYÓN </div>
            <a href="#" class="cart-link" onclick="toggleCart()">
                🛒 Carrito (<span id="cart-count">0</span>)
            </a>
        </div>
    </div>
    
    <div class="hero">
        <h1>ROPA PARA NUESTRA PROVINCIA</h1>
        <p>Ropa para hombre moderno y sofisticado. Casacas, camisas, pantalones, polos y más.</p>
    </div>
    
    <div class="search-container">
        <form method="POST" class="search-form" id="searchForm">
            <input type="hidden" name="pagina" value="{{ pagina }}">
            <div class="filtros">
                <input type="text" name="tipo" placeholder="casaca, polo, hoodie..." value="{{ tipo }}">
                <input type="text" name="talla" placeholder="S, M, L..." value="{{ talla }}">
                <input type="text" name="color" placeholder="negro, blanco..." value="{{ color }}">
                <input type="text" name="genero" placeholder="hombre" value="{{ genero }}">
                <input type="number" name="precio_min" placeholder="Mín" value="{{ precio_min }}" min="0">
                <input type="number" name="precio_max" placeholder="Máx" value="{{ precio_max }}" min="0">
                <select name="orden">
                    <option value="mas_vendidos" {{ 'selected' if orden == 'mas_vendidos' }}>Más vendidos</option>
                    <option value="precio_asc" {{ 'selected' if orden == 'precio_asc' }}>Precio bajo</option>
                    <option value="precio_desc" {{ 'selected' if orden == 'precio_desc' }}>Precio alto</option>
                </select>
            </div>
            <button type="submit" class="btn-buscar">Buscar {{ resultados|length }} productos</button>
        </form>
    </div>
    
    <div class="results">
        <h2>{{ resultados|length }} Resultados</h2>
        <div class="products-grid">
            {% for r in resultados %}
            <div class="product-card">
                <div class="product-img" style="background-image: url('{{ r.img }}');">
                    {% if r.descuento > 0 %}
                    <div class="sale-badge">{{ r.descuento }}% OFF</div>
                    {% endif %}
                    <div class="rating">{{ r.rating }}⭐ ({{ r.vendidos }})</div>
                </div>
                <div class="product-info">
                    <div class="marca">{{ r.marca }}</div>
                    <div class="product-title">{{ r.tipo.title() }} {{ r.color.title() }}</div>
                    <div class="product-details">Talla: {{ r.talla }} | {{ r.genero.title() }}</div>
                    <div class="price-container">
                        {% if r.descuento > 0 %}
                        <span class="price-old">S/. {{ (r.precio * 1.25)|int }}</span>
                        {% endif %}
                        <span class="price-new">S/. {{ r.precio }}</span>
                    </div>
                    <button class="btn-cart" onclick="agregarCarrito({{ r.id }}, '{{ r.tipo.title() }} {{ r.color.title() }}', {{ r.precio }})">
                        AGREGAR AL CARRITO
                    </button>
                </div>
            </div>
            {% endfor %}
        </div>
        <div class="pagination">
            <button class="page-btn" onclick="cambiarPagina(1)">1</button>
            <button class="page-btn" onclick="cambiarPagina(2)">2</button>
            <button class="page-btn" onclick="cambiarPagina(3)">3</button>
        </div>
    </div>
    
    <div class="cart-modal" id="cart-modal">
        <div class="cart-content">
            <span class="close-cart" onclick="toggleCart()">&times;</span>
            <h3>Tu Carrito</h3>
            <div id="cart-items"></div>
            <div style="font-size: 1.5rem; font-weight: 700; text-align: right; margin: 1.5rem 0;">
                Total: S/. <span id="cart-total">0</span>
            </div>
            <button class="btn-buscar" onclick="checkout()" style="width: 100%;">FINALIZAR COMPRA</button>
        </div>
    </div>
    
    <div class="footer">
        <p>Delivery a todo el Perú | Pagos seguros | e-commerce@thecult.com.pe | +51 970 592 265</p>
    </div>

    <script>
        let carrito = [];
        function toggleCart() {
            document.getElementById('cart-modal').style.display = 
                document.getElementById('cart-modal').style.display === 'block' ? 'none' : 'block';
            actualizarCarritoUI();
        }
        function agregarCarrito(id, nombre, precio) {
            carrito.push({id: id, nombre: nombre, precio: precio});
            actualizarCarritoUI();
            let btn = event.target;
            btn.textContent = '¡AGREGADO!';
            btn.style.background = '#d4a574';
            setTimeout(() => {
                btn.textContent = 'AGREGAR AL CARRITO';
                btn.style.background = '';
            }, 1500);
        }
        function actualizarCarritoUI() {
            document.getElementById('cart-count').textContent = carrito.length;
            let html = '', total = 0;
            carrito.forEach(item => {
                total += item.precio;
                html += `<div style="display: flex; justify-content: space-between; padding: 1rem 0; border-bottom: 1px solid #eee;">
                    <span>${item.nombre}</span>
                    <span style="font-weight: 600;">S/. ${item.precio}</span>
                </div>`;
            });
            document.getElementById('cart-items').innerHTML = html || '<p style="text-align: center; color: #666;">Carrito vacío</p>';
            document.getElementById('cart-total').textContent = total.toFixed(2);
        }
        function cambiarPagina(pagina) {
            document.querySelector('input[name="pagina"]').value = pagina;
            document.getElementById('searchForm').submit();
        }
        function checkout() {
            if (carrito.length === 0) return alert('Carrito vacío');
            alert('¡Compra exitosa! Gracias por comprar en THE CULT');
            carrito = []; actualizarCarritoUI(); toggleCart();
        }
        window.onclick = (e) => { if (e.target.id === 'cart-modal') toggleCart(); };
        actualizarCarritoUI();
    </script>
</body>
</html>
    '''
    return render_template_string(html, resultados=resultados, pagina=pagina, tipo=tipo, talla=talla, color=color, genero=genero, precio_min=precio_min, precio_max=precio_max, orden=orden)

if __name__ == '__main__':
    app.run(debug=True, use_reloader=False, host='0.0.0.0', port=5000)