import dash 
from dash import html, dcc, Input, Output, callback
import plotly.graph_objects as go
import numpy as np

dash.register_page(__name__, path='/inicio', name='Inicio')

# --- CONFIGURACIÓN DE COLORES ---
COLOR_DATOS = "#1e4d94"
COLOR_SEC = "#3fa9f5"
COLOR_TITULO = "#10316b"
COLOR_FONDO = "#ffffff"

layout = html.Div([

    # ---------------------------
    # 1. ENCABEZADO Y BIENVENIDA
    # ---------------------------
    html.Div([
        html.H1("¡Bienvenido al Curso de Técnicas de Modelamiento Matemático!", 
                className="welcome-title"),
        html.H3("Aquí descubrirás cómo usar las matemáticas para comprender, predecir y controlar fenómenos reales.", 
                className="welcome-subtitle"),
    ], style={'marginBottom': '30px', 'textAlign': 'center'}),

    # ---------------------------
    # 2. INTRODUCCIÓN (Imagen + Lista)
    # ---------------------------
    html.Div([
        html.Div([
            # Contenedor flex para alinear imagen y texto
            html.Div([
                html.Img(src="assets/imagenes/imagen1.jpg",
                         className="intro-image", 
                         style={'width': '100%', 'borderRadius': '12px', 'border': '1px solid #e1e4e8'}),
            ], style={'flex': '1', 'minWidth': '300px'}),

            html.Div([
                html.H2("¿Qué aprenderás en este curso?", className="title", style={'marginTop': '0'}),
                html.Ul([
                    html.Li([html.B("Modelar fenómenos reales"), " mediante ecuaciones diferenciales."]),
                    html.Li([html.B("Analizar estabilidad"), " de sistemas dinámicos."]),
                    html.Li([html.B("Simular comportamientos"), " usando métodos numéricos (Runge-Kutta)."]),
                    html.Li([html.B("Resolver problemas"), " como epidemias, vibraciones o crecimiento poblacional."]),
                ], className="intro-list")
            ], style={'flex': '1', 'minWidth': '300px', 'paddingLeft': '20px'})
        ], className="intro-container")
    ], className="content", style={'marginBottom': '30px'}),

    # ---------------------------
    # 3. PANEL DE GRÁFICOS (GRID 2x2)
    # ---------------------------
    html.Div([
        html.H3("Visualizaciones Dinámicas de Sistemas", className="graph-title"),
        
        # Usamos CSS Grid aquí para que quede perfecto y no extendido
        html.Div([
            # Gráfica 1
            html.Div([
                dcc.Graph(id='logistic-graph', style={'height': '300px'})
            ], style={'border': '1px solid #f0f0f0', 'borderRadius': '8px', 'padding': '10px'}),

            # Gráfica 2
            html.Div([
                dcc.Graph(id='vectorfield-graph', style={'height': '300px'})
            ], style={'border': '1px solid #f0f0f0', 'borderRadius': '8px', 'padding': '10px'}),

            # Gráfica 3
            html.Div([
                dcc.Graph(id='pendulum-graph', style={'height': '300px'})
            ], style={'border': '1px solid #f0f0f0', 'borderRadius': '8px', 'padding': '10px'}),

            # Gráfica 4
            html.Div([
                dcc.Graph(id='logmap-graph', style={'height': '300px'})
            ], style={'border': '1px solid #f0f0f0', 'borderRadius': '8px', 'padding': '10px'}),

        ], style={
            'display': 'grid', 
            'gridTemplateColumns': 'repeat(auto-fit, minmax(400px, 1fr))', 
            'gap': '20px',
            'marginTop': '20px'
        })

    ], className="content"),

    dcc.Interval(id='animation-interval', interval=150, n_intervals=0)

# AQUI ESTÁ EL TRUCO: maxWidth limitado a 1200px para que no se estire en pantallas grandes
], className="page-container", style={'maxWidth': '1200px', 'margin': '0 auto'})


# ----------------------------------------------------------
#                 CALLBACKS
# ----------------------------------------------------------
@callback(
    Output('logistic-graph', 'figure'),
    Output('vectorfield-graph', 'figure'),
    Output('pendulum-graph', 'figure'),
    Output('logmap-graph', 'figure'),
    Input('animation-interval', 'n_intervals')
)
def update_graphs(n):
    # Configuración común para limpieza visual
    layout_common = dict(
        margin=dict(l=40, r=20, t=40, b=30),
        template="plotly_white",
        font=dict(family='Outfit', size=11, color='#555'),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)'
    )

    # 1. CRECIMIENTO LOGÍSTICO
    t = np.linspace(0, 10, 100)
    r = 0.5 + 0.1*np.sin(n*0.1)
    K = 100; P0 = 5
    P = K / (1 + ((K-P0)/P0) * np.exp(-r*t))
    
    fig_log = go.Figure(go.Scatter(x=t, y=P, line=dict(color=COLOR_DATOS, width=3), fill='tozeroy', fillcolor='rgba(30, 77, 148, 0.1)'))
    fig_log.update_layout(title="<b>Crecimiento Logístico</b>", yaxis_title="Población P(t)", **layout_common)

    # 2. CAMPO VECTORIAL (2D para mejor visualización en dashboard)
    x = np.linspace(-2, 2, 10)
    y = np.linspace(-2, 2, 10)
    X, Y = np.meshgrid(x, y)
    U = Y; V = -X # Oscilador armónico simple
    
    fig_vec = go.Figure(go.Scatter(x=[], y=[])) # Placeholder base
    # Añadimos flechas (Quiver plot simulado)
    fig_vec = go.Figure(data=go.Cone(x=X.flatten(), y=Y.flatten(), z=np.zeros_like(X).flatten(), 
                                     u=U.flatten(), v=V.flatten(), w=np.zeros_like(U).flatten(),
                                     colorscale='Blues', showscale=False, sizemode="absolute", sizeref=0.5))
    fig_vec.update_layout(title="<b>Campo Vectorial (Fase)</b>", scene=dict(zaxis=dict(visible=False), xaxis=dict(visible=False), yaxis=dict(visible=False)), margin=dict(l=0, r=0, t=30, b=0))

    # 3. PÉNDULO
    t2 = np.linspace(0, 20, 150)
    gamma = 0.1
    theta = np.exp(-gamma*t2) * np.cos(2*t2 + n*0.1)
    fig_pen = go.Figure(go.Scatter(x=t2, y=theta, line=dict(color=COLOR_SEC, width=2)))
    fig_pen.update_layout(title="<b>Péndulo Amortiguado</b>", yaxis_title="Ángulo θ", **layout_common)

    # 4. MAPA LOGÍSTICO
    r_val = 2.8 + 1.1 * (0.5 + 0.5*np.sin(n*0.05)) # Varía r entre 2.8 y 3.9
    x_vals = [0.4]; 
    for _ in range(50): x_vals.append(r_val * x_vals[-1] * (1 - x_vals[-1]))
    
    fig_map = go.Figure(go.Scatter(y=x_vals, mode='lines+markers', marker=dict(size=5), line=dict(color='#e11d48', width=1)))
    fig_map.update_layout(title=f"<b>Caos (r = {r_val:.2f})</b>", yaxis_range=[0,1], **layout_common)

    return fig_log, fig_vec, fig_pen, fig_map