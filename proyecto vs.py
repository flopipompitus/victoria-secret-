import streamlit as st

# Título de la app
st.title("Victoria’s Secret Runway")

# Menú para navegar entre secciones
menu = st.sidebar.selectbox("Navega por:", ["Home", "Runway", "Contacto", "Contacto 2", "Contacto 3", "Contacto 4"])

if menu == "Home":
    st.header("Bienvenidos a Victoria’s Secret Runway")
    st.write("""
    Victoria’s Secret Runway es una app que permite a los fanáticos del icónico desfile descubrir los looks más glamorosos, estilos y secretos del evento más esperado en el mundo de la moda.
    
    Dirigida a jóvenes amantes del estilo, la app ofrece imágenes, videos y curiosidades para inspirar tu propio look.
    """)
    
elif menu == "Runway":
    st.header("Explora los segmentos del desfile")
    segmento = st.selectbox("Elige un segmento:", ["Lingerie", "Fantasy Bra", "Swimwear"])
    
    if segmento == "vs 1":
        st.image("victoria secret/vs 1", caption="Look Lingerie")
        st.write("chicas de pasarela vs.")
        
    elif segmento == "vs 2":
        st.image("victoria secret/vs 2", caption="Fantasy Bra")
        st.write(" chicas invitadas ")
        
    elif segmento == "vs 3":
        st.image("victoria secret/vs 3", caption="Swimwear")
        st.write("chicas!")
        
    elif segmento == "vs 1":
        st.image("victoria secret/download", caption="karol g")
        st.write("karol g cantando en la pasarela 2025.")
        
    elif segmento == "download(2)":
        st.image("victoria secret/download(2)", caption="splash vs")
        st.write("todos los spash de vs")
        
elif menu == "Contacto":
    st.write("Integrantes del equipo:")
    st.write("- flo lagos (Developer)")
    st.write("- aylin cerda (Product Manager)")
    st.write("- agustina(CEO)")
    st.write("Curso:tercero Medio blue")
    
elif menu == "Contacto 2":
        
    # Mostrar una imagen local (archivo en tu carpeta del proyecto)
    st.image("imagenes/vs 1.jpg", caption="Mi primera imagen", use_container_width=True)

    # Mostrar varias imágenes en columnas
    col1, col2, col3 = st.columns(3)
    with col1:
        st.video("imagenes/Download.mp4")
    with col2:
        st.image("imagenes/vs 2.jpg", caption="Imagen 2", use_container_width=True)
    with col3:
        st.image("imagenes/vs 3.jpg", caption="Imagen 3", use_container_width=True)

    # Mostrar una imagen desde internet
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/3/3f/Placeholder_view_vector.svg/800px-Placeholder_view_vector.svg.png",
             caption="Imagen desde la web", use_container_width=True)
    
elif menu == "Contacto 3":
    st.header("splash de victoria secret")
    st.write("te mostraremos todos los splash de vs y sus olores que son deliiosos mi fav es el de coconut y love spell")
    st.image("imagenes/splash.jpg", caption="splash vs")
    
elif menu == "Contacto 4":
    st.header("💫Renacer en alas de inclusión")
    st.write("""
    
    En el desfile de Victoria’s Secret 2025, la magia volvió a brillar ✨. Tras años de pausa, las alas regresaron con más fuerza que nunca, llevando un mensaje de diversidad, empoderamiento y belleza reaLas leyendas de la pasarela 👠 como Adriana Lima, Alessandra Ambrosio y Candice Swanepoel compartieron escenario con nuevas estrellas 🌟, mostrando que la elegancia no tiene edad, talla ni color.
    El show se encendió con la energía de Karol G, Missy Elliott y TWICE 🎶🔥, fusionando ritmo, moda y actitud. cada paso, cada ala y cada mirada contaron una historia: la de una marca que renace, transformándose para celebrar que todas las mujeres son sus propias alas 🕊️💗
    """
    )
        
    st.image("imagenes/desfile10.png", caption="splash vs")
    