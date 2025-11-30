import dash 
from dash import html, dcc
import plotly.graph_objects as go
import numpy as np
from scipy.integrate import odeint

dash.register_page(__name__, path="/Proyecto/evolucion_promotores_activos", name="Resultados: Evolución Promotores Activos")

# --- NUEVA PALETA DE COLORES CLARA ---
COLOR_INFECTADOS = '#0077B6'      # Azul profesional
COLOR_TITULO = '#5A189A'          # Morado elegante
COLOR_TEXTO = '#333333'           # Gris oscuro
COLOR_FONDO = '#FFFFFF'           # Fondo blanco
COLOR_CONTENEDOR = '#F7F7F7'      # Fondo suave
COLOR_GRID = '#CED4DA'            # Gris claro
COLOR_ZEROLINE = '#ADB5BD'        # Línea cero tenue

def modelo_sir(y, t, b, g):
    S, I, R = y
    dS_dt = -b * S * I
    dI_dt = b * S * I - g * I
    dR_dt = g * I
    return [dS_dt, dI_dt, dR_dt]

# --- Condiciones iniciales ---
N = 10000.0
I0 = 10.0
S0 = N - I0
R0_init = 0.0
y0 = [S0, I0, R0_init]
t = np.linspace(0, 100, 100)

gamma_base = 0.25
R0_base = 2.5
beta_base = R0_base * gamma_base / N

sol1 = odeint(modelo_sir, y0, t, args=(beta_base, gamma_base))
I1 = sol1[:, 1]

beta_double = beta_base * 2
sol2 = odeint(modelo_sir, y0, t, args=(beta_double, gamma_base))
I2 = sol2[:, 1]

gamma_double = gamma_base * 2
sol3 = odeint(modelo_sir, y0, t, args=(beta_base, gamma_double))
I3 = sol3[:, 1]


# --- GRÁFICO ESTILO PROFESIONAL (CLARO) ---
def crear_grafico_infectados(tiempo, datos_i, titulo, y_max=None):

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=tiempo, y=datos_i, mode='lines', 
        name='I(t)',
        line=dict(color=COLOR_INFECTADOS, width=3)
    ))

    fig.update_layout(
        title=dict(text=f"<b>{titulo}</b>", x=0.5, font=dict(size=16, color=COLOR_TITULO)),
        xaxis_title="Días",
        yaxis_title="Personas",
        paper_bgcolor=COLOR_FONDO,
        plot_bgcolor=COLOR_CONTENEDOR,
        font=dict(color=COLOR_TEXTO, size=12),
        margin=dict(l=40, r=20, t=50, b=40),
        height=330
    )

    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor=COLOR_GRID, zeroline=False)
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor=COLOR_GRID, zeroline=False)

    # Rango opcional
    if y_max:
        fig.update_yaxes(range=[0, y_max])

    return fig


fig_base = crear_grafico_infectados(t, I1, "I(t) - Escenario Base", y_max=2500)
fig_b_double = crear_grafico_infectados(t, I2, "I(t) - β Doble", y_max=5000)
fig_k_double = crear_grafico_infectados(t, I3, "I(t) - γ Doble", y_max=300)

# --- DISTRIBUCIÓN VISUAL MEJORADA ---
layout = html.Div([

    html.H1("Evolución de Promotores Activos I(t)", 
            style={'textAlign': 'center', 'color': COLOR_TITULO, 
                   'paddingBottom': '10px', 'fontSize': '28px'}),

    html.P("Comparación de escenarios bajo variación de β y γ", 
           style={'textAlign': 'center', 'color': '#555', 'marginBottom': '30px'}),

    html.Div([
        # Primera fila de gráficos (2 columnas)
        html.Div([
            html.Div([dcc.Graph(figure=fig_base, config={'displayModeBar': False})],
                     className="card"),
            html.Div([dcc.Graph(figure=fig_b_double, config={'displayModeBar': False})],
                     className="card"),
        ], style={'display': 'flex', 'gap': '20px', 'flexWrap': 'wrap'}),

        # Segunda fila con un solo gráfico centrado
        html.Div([
            html.Div([dcc.Graph(figure=fig_k_double, config={'displayModeBar': False})],
                     className="card", 
                     style={'maxWidth': '60%', 'minWidth': '300px', 'margin': '0 auto'})
        ])
    ], style={'backgroundColor': COLOR_CONTENEDOR, 
              'borderRadius': '10px',
              'padding': '20px'}),

    # --- Interpretación ---
    html.Div([
        html.H3("Interpretación de los Escenarios", style={'color': COLOR_TITULO}),
        dcc.Markdown(r'''
        **1. Escenario Base ($R_0 \approx 2.5$)**  
        La curva muestra un crecimiento moderado y un pico alrededor del día 25.

        **2. β Doble (tasa de transmisión alta)**  
        El contagio social se acelera enormemente:  
        ✔ El pico es **mucho más alto**  
        ✔ Ocurre **mucho antes**  
        ✔ Indica rápida difusión de la plataforma

        **3. γ Doble (mayor abandono/recuperación)**  
        ✔ Reduce fuertemente I(t)  
        ✔ La curva se aplana  
        ✔ La adopción pierde fuerza rápidamente  
        ''', mathjax=True, style={'color': '#444', 'fontSize': '16px'})
    ], style={'marginTop': '40px', 'maxWidth': '900px', 'margin': '0 auto'})


], style={
    'backgroundColor': COLOR_FONDO, 
    'minHeight': '100vh', 
    'padding': '30px',
    'fontFamily': 'sans-serif'
})
