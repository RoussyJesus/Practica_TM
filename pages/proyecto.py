import dash
from dash import html, dcc
import plotly.graph_objects as go
import numpy as np
from scipy.integrate import odeint

dash.register_page(__name__, path="/Proyecto/Proyecto", name="Proyecto Modelo SIR")

# Colores claros
COLOR_SUCEPTIBLES = '#1f77b4'  # Azul claro
COLOR_INFECTADOS = '#ff7f0e'   # Naranja
COLOR_RECUPERADOS = '#2ca02c'  # Verde
COLOR_TITULO = '#6A1B9A'       # Morado
COLOR_TEXTO = '#000000'        # Negro
COLOR_FONDO = '#FFFFFF'        # Fondo blanco
COLOR_GRID = '#DDDDDD'         # Grid gris claro

# Modelo SIR
def modelo_sir(y, t, b, g):
    S, I, R = y
    if S < 0: S = 0
    if I < 0: I = 0
    dS_dt = -b * S * I
    dI_dt = b * S * I - g * I
    dR_dt = g * I
    return [dS_dt, dI_dt, dR_dt]

# Condiciones iniciales
N_texto = 7138.0
beta = 1.0 / 7138.0
gamma = 0.40
S0 = 7137.0
I0 = 1.0
R0 = 0.0
y0 = [S0, I0, R0]
N = S0 + I0 + R0
t = np.linspace(0, 40, 400)

# Solución SIR
solucion = odeint(modelo_sir, y0, t, args=(beta, gamma))
S, I, R = solucion.T

# Infectados día 6
t_6 = np.linspace(0, 6, 100)
sol_6 = odeint(modelo_sir, y0, t_6, args=(beta, gamma))
I_6 = sol_6.T[1]
valor_I_6 = I_6[-1]

# Crear gráfico
fig = go.Figure()
fig.add_trace(go.Scatter(x=t, y=S, mode='lines', name='Susceptibles S(t)',
                         line=dict(color=COLOR_SUCEPTIBLES, width=2.5)))
fig.add_trace(go.Scatter(x=t, y=I, mode='lines', name='Infectados I(t)',
                         line=dict(color=COLOR_INFECTADOS, width=3),
                         fill='tozeroy', fillcolor='rgba(255,127,14,0.3)'))
fig.add_trace(go.Scatter(x=t, y=R, mode='lines', name='Recuperados R(t)',
                         line=dict(color=COLOR_RECUPERADOS, width=2.5)))

fig.update_layout(
    title=dict(text="<b>Modelo SIR - Universidad de San Marcos</b>", x=0.5,
               font=dict(size=16, color=COLOR_TITULO)),
    xaxis_title="Tiempo (días)",
    yaxis_title="Número de personas",
    paper_bgcolor=COLOR_FONDO,
    plot_bgcolor=COLOR_FONDO,
    font=dict(color=COLOR_TEXTO),
    legend=dict(orientation='v', y=0.95, x=0.95, bgcolor='rgba(255,255,255,0.8)', bordercolor=COLOR_GRID),
    margin=dict(l=40, r=40, t=60, b=60)
)

fig.update_xaxes(showgrid=True, gridcolor=COLOR_GRID, zerolinecolor=COLOR_GRID, linecolor=COLOR_TEXTO, range=[0, 40])
fig.update_yaxes(showgrid=True, gridcolor=COLOR_GRID, zerolinecolor=COLOR_GRID, linecolor=COLOR_TEXTO, range=[0, N*1.01])

# Textos explicativos
texto_intro = r"$$ \frac{dS}{dt} = -\beta S I $$ $$ \frac{dI}{dt} = \beta S I - \gamma I $$ $$ \frac{dR}{dt} = \gamma I $$"
texto_condiciones = f"**Condiciones:** $S_0={S0}, I_0={I0}, R_0={R0}, \\beta=1/7138, \\gamma=0.40$"
texto_pregunta_5 = f"**5. Infectados día 6:** $I(6) \\approx {valor_I_6:.2f}$"

# Layout de la página
layout = html.Div([
    html.Div([
        html.H2("Proyecto: Modelo SIR (U. de San Marcos)", style={'color': COLOR_TITULO, 'textAlign': 'center'}),
        dcc.Graph(figure=fig, style={"height": "550px", "width": "100%"}),
    ], style={'marginBottom': '30px'}),
    
    html.Div([
        html.H2("Datos del Modelo", style={'color': COLOR_TITULO}),
        dcc.Markdown(texto_intro, mathjax=True, style={'color': COLOR_TEXTO, 'fontSize': '15px'}),
        dcc.Markdown(texto_condiciones, mathjax=True, style={'color': COLOR_TEXTO, 'fontSize': '15px'}),
        dcc.Markdown(texto_pregunta_5, mathjax=True, style={'color': COLOR_TEXTO, 'fontSize': '15px'})
    ], style={'maxWidth': '800px', 'margin': '0 auto'})
], style={'backgroundColor': COLOR_FONDO, 'minHeight': '100vh', 'padding': '20px', 'fontFamily': 'sans-serif'})
