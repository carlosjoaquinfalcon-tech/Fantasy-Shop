
import streamlit as st
from dataclasses import dataclass, asdict
import pandas as pd

st.set_page_config(page_title="Fantasy Shop", page_icon="🧙", layout="wide")

st.markdown("""
<style>
.stApp {background:#111018;}
h1,h2,h3 {color:#c77dff;}
.stButton>button {background:#7b2cbf;color:white;}
</style>
""", unsafe_allow_html=True)

@dataclass
class Producto:
    ID_Producto:int
    Nombre:str
    Categoria:str
    Precio_USD:float
    Stock_Disponible:int
    Compatible_VR:bool
    Requiere_Calibracion:bool

def cargar_productos():
    return [
        Producto(1001,"Fantasy Haptic Suit X1","Traje Háptico",1499.99,12,True,True),
        Producto(1002,"Fantasy Vision VR Pro","Gafas VR",899.99,25,True,False),
        Producto(1003,"Fantasy Phantom Gloves","Guantes Hápticos",499.99,18,True,True),
        Producto(1004,"Fantasy Motion Tracker","Sensores",299.99,40,True,False),
        Producto(1005,"Fantasy Speed Glide Pro","Mouse Glides",39.99,100,False,False)
    ]

if "productos" not in st.session_state:
    st.session_state.productos = cargar_productos()

if "carrito" not in st.session_state:
    st.session_state.carrito = []

menu = st.sidebar.radio("Menú",[
    "Inicio","Catálogo","Carrito","Alta","Modificar","Eliminar","Estadísticas"
])

if menu == "Inicio":
    st.title("🧙 Fantasy Shop")
    st.subheader("Gaming inmersivo y realidad virtual")
    st.write("Fantasy Shop comercializa trajes hápticos, gafas VR, guantes hápticos y accesorios premium.")

    c1,c2,c3 = st.columns(3)
    c1.metric("Productos", len(st.session_state.productos))
    c2.metric("Categorías", len(set(p.Categoria for p in st.session_state.productos)))
    valor = sum(p.Precio_USD*p.Stock_Disponible for p in st.session_state.productos)
    c3.metric("Inventario USD", f"{valor:,.2f}")

    st.markdown("### 🔥 Productos Destacados")
    st.info("Fantasy Haptic Suit X1")
    st.info("Fantasy Vision VR Pro")
    st.info("Fantasy Phantom Gloves")

elif menu == "Catálogo":
    st.title("📦 Catálogo")

    buscar = st.text_input("Buscar producto")
    categorias = ["Todas"] + sorted(list(set(p.Categoria for p in st.session_state.productos)))
    filtro = st.selectbox("Categoría", categorias)

    for p in st.session_state.productos:

        if buscar.lower() not in p.Nombre.lower():
            continue

        if filtro != "Todas" and filtro != p.Categoria:
            continue

        st.subheader(p.Nombre)
        st.write(f"Categoría: {p.Categoria}")
        st.write(f"Precio Base: USD {p.Precio_USD}")
        st.write(f"Stock: {p.Stock_Disponible}")

        if st.button(f"Agregar {p.ID_Producto}"):
            st.session_state.carrito.append({
                "producto": p.Nombre,
                "categoria": p.Categoria,
                "precio_base": p.Precio_USD,
                "precio_final": p.Precio_USD,
                "detalle": "Sin personalizar"
            })
            st.success("Producto agregado al carrito")

        st.markdown("---")

elif menu == "Carrito":
    st.title("🛒 Carrito")

    if len(st.session_state.carrito) == 0:
        st.info("No hay productos en el carrito.")
    else:

        for i,item in enumerate(st.session_state.carrito):

            st.subheader(item["producto"])
            st.write(f"Precio actual: USD {item['precio_final']:.2f}")

            if item["categoria"] == "Traje Háptico":
                color = st.selectbox("Color",["Negro","Violeta","Rojo","Blanco"],key=f"c{i}")
                intensidad = st.selectbox("Intensidad",["Baja","Media","Alta"],key=f"in{i}")
                sensores = st.checkbox("Sensores extra",key=f"s{i}")
                grabado = st.text_input("Grabado personalizado",key=f"g{i}")

                if st.button("Aplicar Personalización",key=f"p{i}"):
                    total = item["precio_base"]
                    if intensidad == "Media":
                        total += 50
                    elif intensidad == "Alta":
                        total += 100
                    if sensores:
                        total += 150
                    if grabado:
                        total += 25

                    item["precio_final"] = total
                    item["detalle"] = f"Color:{color} | Intensidad:{intensidad} | Sensores:{sensores} | Grabado:{grabado}"

            elif item["categoria"] == "Gafas VR":
                audio = st.checkbox("Audio integrado",key=f"a{i}")
                correa = st.checkbox("Correa premium",key=f"co{i}")
                vision = st.checkbox("Campo visual avanzado",key=f"v{i}")

                if st.button("Aplicar VR",key=f"vr{i}"):
                    total = item["precio_base"]
                    if audio: total += 80
                    if correa: total += 60
                    if vision: total += 120

                    item["precio_final"] = total
                    item["detalle"] = f"Audio:{audio} | Correa:{correa} | Visión:{vision}"

            elif item["categoria"] == "Guantes Hápticos":
                talle = st.selectbox("Talle",["S","M","L","XL"],key=f"t{i}")
                sensibilidad = st.selectbox("Sensibilidad",["Baja","Media","Alta"],key=f"se{i}")

                if st.button("Aplicar Guantes",key=f"gu{i}"):
                    total = item["precio_base"]
                    if sensibilidad == "Media":
                        total += 30
                    elif sensibilidad == "Alta":
                        total += 60

                    item["precio_final"] = total
                    item["detalle"] = f"Talle:{talle} | Sensibilidad:{sensibilidad}"

            st.write("Configuración:", item["detalle"])

            if st.button("Eliminar del carrito", key=f"e{i}"):
                st.session_state.carrito.pop(i)
                st.rerun()

            st.markdown("---")

        total_carrito = sum(x["precio_final"] for x in st.session_state.carrito)
        st.success(f"💰 Total del carrito: USD {total_carrito:.2f}")

elif menu == "Alta":
    st.title("➕ Alta de Producto")

    with st.form("alta"):
        idp = st.number_input("ID Producto", min_value=1)
        nombre = st.text_input("Nombre")
        categoria = st.selectbox("Categoría",
        ["Traje Háptico","Gafas VR","Guantes Hápticos","Sensores","Mouse Glides"])
        precio = st.number_input("Precio USD", min_value=0.0)
        stock = st.number_input("Stock", min_value=0)

        if st.form_submit_button("Guardar"):
            st.session_state.productos.append(
                Producto(int(idp),nombre,categoria,float(precio),int(stock),True,False)
            )
            st.success("Producto agregado")

elif menu == "Modificar":
    st.title("✏️ Modificar Producto")

    ids = [p.ID_Producto for p in st.session_state.productos]

    if ids:
        elegido = st.selectbox("ID", ids)
        prod = next(p for p in st.session_state.productos if p.ID_Producto == elegido)

        nombre = st.text_input("Nombre", prod.Nombre)
        precio = st.number_input("Precio", value=float(prod.Precio_USD))

        if st.button("Actualizar"):
            prod.Nombre = nombre
            prod.Precio_USD = precio
            st.success("Producto actualizado")

elif menu == "Eliminar":
    st.title("🗑️ Eliminar Producto")

    ids = [p.ID_Producto for p in st.session_state.productos]

    if ids:
        elegido = st.selectbox("Seleccione ID", ids)

        if st.button("Eliminar"):
            st.session_state.productos = [
                p for p in st.session_state.productos
                if p.ID_Producto != elegido
            ]
            st.success("Producto eliminado")

elif menu == "Estadísticas":
    st.title("📊 Estadísticas")

    total = len(st.session_state.productos)
    stock = sum(p.Stock_Disponible for p in st.session_state.productos)
    valor = sum(p.Stock_Disponible*p.Precio_USD for p in st.session_state.productos)
    carrito = sum(x["precio_final"] for x in st.session_state.carrito)

    st.metric("Productos", total)
    st.metric("Stock Total", stock)
    st.metric("Valor Inventario USD", f"{valor:,.2f}")
    st.metric("Valor Carrito USD", f"{carrito:,.2f}")

    st.dataframe(pd.DataFrame([asdict(p) for p in st.session_state.productos]), use_container_width=True)
