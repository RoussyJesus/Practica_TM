import dash
from dash import html, dcc
import plotly.graph_objects as go
import numpy as np
from scipy.integrate import odeint

dash.register_page(__name__, path="/Proyecto/numero_acumulado_adoptando_pasivos", name="Resultados: Adoptantes Pasivos R(t)")

# Colores claros
COLOR_BASELINE = '#1f77b4'   # Azul
COLOR_B_DOUBLE = '#ff7f0e'   # Naranja
COLOR_K_DOUBLE = '#2ca02c'   # Verde
COLOR_TITULO = '#6A1B9A'     # Morado
COLOR_TEXTO = '#000000'      # Negro
COLOR_FONDO = '#FFFFFF'      # Fondo blanco
COLOR_GRID = '#DDDDDD'       # Grid gris claro

# Modelo SIR
def modelo_sir(y, t, b, g):
    S, I, R = y
    dS_dt = -b * S * I
    dI_dt = b * S * I - g * I
    dR_dt = g * I
    return [dS_dt, dI_dt, dR_dt]

# Condiciones iniciales
N = 10000.0
I0 = 10.0
S0 = N - I0
R0_init = 0.0
y0 = [S0, I0, R0_init]
t = np.linspace(0, 100, 100)

# Parámetros base
gamma_base = 0.25
R0_base = 2.5
beta_base = R0_base * gamma_base / N

# Simulaciones
sol1 = odeint(modelo_sir, y0, t, args=(beta_base, gamma_base))
R_base = sol1[:, 2]

sol2 = odeint(modelo_sir, y0, t, args=(beta_base*2, gamma_base))
R_b_double = sol2[:, 2]

sol3 = odeint(modelo_sir, y0, t, args=(beta_base, gamma_base*2))
R_k_double = sol3[:, 2]

# Función para crear gráficos
def crear_grafico(tiempo, datos, titulo, color_linea, y_max=None):
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=tiempo, y=datos, mode='lines', 
        name=titulo,
        line=dict(color=color_linea, width=3)
    ))
    fig.update_layout(
        title=dict(text=f"<b>{titulo}</b>", x=0.5, font=dict(size=16, color=COLOR_TITULO)),
        xaxis_title="Días",
        yaxis_title="Personas",
        paper_bgcolor=COLOR_FONDO,
        plot_bgcolor=COLOR_FONDO,
        font=dict(color=COLOR_TEXTO, size=12),
        margin=dict(l=50, r=20, t=60, b=50),
        height=350,
    )
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor=COLOR_GRID, griddash='dot',
                     zeroline=False, linecolor=COLOR_TEXTO, mirror=True)
    yaxis_config = dict(showgrid=True, gridwidth=1, gridcolor=COLOR_GRID, griddash='dot',
                        zeroline=False, linecolor=COLOR_TEXTO, mirror=True)
    if y_max:
        yaxis_config['range'] = [0, y_max]
    fig.update_yaxes(yaxis_config)
    return fig

# Crear gráficos
fig_base = crear_grafico(t, R_base, "Baseline (escenario)", COLOR_BASELINE, y_max=9500)
fig_b_double = crear_grafico(t, R_b_double, "b_double (escenario)", COLOR_B_DOUBLE, y_max=10200)
fig_k_double = crear_grafico(t, R_k_double, "k_double (escenario)", COLOR_K_DOUBLE, y_max=4000)

# Layout Dash
layout = html.Div([
    html.H1("Adoptantes Pasivos R(t): Acumulados", 
            style={'textAlign': 'center', 'color': COLOR_TITULO, 'paddingBottom': '20px', 'fontSize': '26px'}),

    html.Div([
        html.Div([dcc.Graph(figure=fig_base, config={'displayModeBar': False})],
                 style={'flex': '1', 'minWidth': '300px', 'padding': '10px'}),
        html.Div([dcc.Graph(figure=fig_b_double, config={'displayModeBar': False})],
                 style={'flex': '1', 'minWidth': '300px', 'padding': '10px'}),
    ], style={'display': 'flex', 'flexWrap': 'wrap', 'justifyContent': 'center', 'width': '100%'}),

    html.Div([
        html.Div([dcc.Graph(figure=fig_k_double, config={'displayModeBar': False})],
                 style={'width': '60%', 'minWidth': '300px', 'margin': '0 auto', 'padding': '10px'})
    ], style={'width': '100%', 'marginTop': '15px'}),

    html.Div([
        html.H4("Interpretación: Acumulación de Adoptantes", style={'color': COLOR_BASELINE}),
        dcc.Markdown(r'''
        Los gráficos muestran el número acumulado de **Adoptantes Pasivos** $R(t)$:

        1.  **Baseline:** Crecimiento estándar, alcanzando ~90% de adopción.
        2.  **b_double:** Adopción acelerada, llegando al 100% hacia el día 40.
        3.  **k_double:** Incrementa la tasa de recuperación sin contagio; solo ~3700 personas adoptan.
        ''', mathjax=True, style={'color': COLOR_TEXTO, 'lineHeight': '1.6', 'fontSize': '15px'})
    ], style={'marginTop': '30px', 'maxWidth': '800px', 'marginLeft': 'auto', 'marginRight': 'auto'})

], style={
    'backgroundColor': COLOR_FONDO,
    'minHeight': '100vh',
    'padding': '25px',
    'fontFamily': 'sans-serif'
})
