import dash 
from dash import html, dcc
import plotly.graph_objects as go
import numpy as np
from scipy.integrate import odeint

dash.register_page(__name__, path="/Proyecto/comparacion_de_las_curvas", name="Resultados: Comparación I(t)")

# Colores claros
COLOR_BASELINE = '#0077CC'
COLOR_BETA_HIGH = '#FF8800'
COLOR_GAMMA_HIGH = '#00AA55'
COLOR_TITULO = '#4A148C'
COLOR_TEXTO = '#333'
COLOR_GRID = '#d9d9d9'
COLOR_BG = '#FFFFFF'
COLOR_BG_CONTAINER = '#F7F7F7'

def modelo_sir(y, t, b, g):
    S, I, R = y
    dS_dt = -b * S * I
    dI_dt = b * S * I - g * I
    dR_dt = g * I
    return [dS_dt, dI_dt, dR_dt]

# Parámetros iniciales
N = 10000.0
I0 = 10.0 
S0 = N - I0
R0_init = 0.0
y0 = [S0, I0, R0_init]
t = np.linspace(0, 100, 100)

gamma_base = 0.25
R0_base = 2.5
beta_base = R0_base * gamma_base / N

# Soluciones
sol1 = odeint(modelo_sir, y0, t, args=(beta_base, gamma_base))
I_base = sol1[:, 1] 

beta_double = beta_base * 2
sol2 = odeint(modelo_sir, y0, t, args=(beta_double, gamma_base))
I_beta = sol2[:, 1]

gamma_double = gamma_base * 2
sol3 = odeint(modelo_sir, y0, t, args=(beta_base, gamma_double))
I_gamma = sol3[:, 1]

# Crear gráfico comparativo
def crear_grafico_comparativo(tiempo, i_base, i_beta, i_gamma):
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=tiempo, y=i_base, mode='lines', 
        name='baseline',
        line=dict(color=COLOR_BASELINE, width=3)
    ))
    fig.add_trace(go.Scatter(
        x=tiempo, y=i_beta, mode='lines', 
        name='b_double',
        line=dict(color=COLOR_BETA_HIGH, width=3)
    ))
    fig.add_trace(go.Scatter(
        x=tiempo, y=i_gamma, mode='lines', 
        name='k_double',
        line=dict(color=COLOR_GAMMA_HIGH, width=3)
    ))

    fig.update_layout(
        title="<b>Comparación I(t) entre escenarios</b>",
        title_x=0.5,
        xaxis_title="Días",
        yaxis_title="Personas",
        paper_bgcolor=COLOR_BG,
        plot_bgcolor=COLOR_BG,
        font=dict(color=COLOR_TEXTO, size=14),
        margin=dict(l=40, r=40, t=60, b=50),
        height=450,
        legend=dict(
            orientation="v",
            yanchor="top",
            y=0.99,
            xanchor="right",
            x=0.99,
            bgcolor="rgba(255,255,255,0.7)"
        )
    )
    
    fig.update_xaxes(
        showgrid=True, gridcolor=COLOR_GRID, zeroline=False,
        linecolor=COLOR_TEXTO, mirror=True
    )
    fig.update_yaxes(
        showgrid=True, gridcolor=COLOR_GRID, zeroline=False,
        linecolor=COLOR_TEXTO, mirror=True
    )
    
    return fig

fig_comparacion = crear_grafico_comparativo(t, I_base, I_beta, I_gamma)

# Layout Dash
layout = html.Div([
    
    html.H1(
        "Comparación de Dinámicas de Difusión",
        style={'textAlign': 'center', 'color': COLOR_TITULO, 'paddingBottom': '20px'}
    ),

    # Contenedor del gráfico (responsive)
    html.Div([
        dcc.Graph(
            figure=fig_comparacion,
            config={'displayModeBar': False},
            style={'width': '100%', 'height': '100%'},
            responsive=True
        )
    ], style={
        'backgroundColor': COLOR_BG_CONTAINER,
        'borderRadius': '12px',
        'padding': '20px',
        'boxShadow': '0 0 12px rgba(0,0,0,0.15)',
        'width': '100%',
        'maxWidth': '900px',
        'margin': '0 auto'
    }),

    html.Div([
        html.H3("Análisis de Sensibilidad de Parámetros", style={'color': COLOR_BASELINE, 'marginTop': '30px'}),

        dcc.Markdown(r'''
        El gráfico compara la evolución de los **Promotores Activos** $I(t)$ bajo tres condiciones:

        1. **Baseline (Azul):**  
           Modelo base con un crecimiento moderado y un pico alrededor del día **25**.

        2. **b_double (Naranja):**  
           Duplicar $\beta$ aumenta la velocidad del contagio social y adelanta el pico al día **10-12**, alcanzando casi **5000** personas.

        3. **k_double (Verde):**  
           Duplicar $\gamma$ aplana la curva y reduce los valores máximos, indicando una adopción más rápida pero menos intensa.
        ''', mathjax=True, style={'color': COLOR_TEXTO, 'lineHeight': '1.6', 'fontSize': '16px'})
        
    ], style={'maxWidth': '900px', 'margin': '0 auto', 'padding': '0 20px'})

], style={
    'backgroundColor': COLOR_BG,
    'minHeight': '100vh',
    'padding': '20px',
    'fontFamily': 'sans-serif'
})
