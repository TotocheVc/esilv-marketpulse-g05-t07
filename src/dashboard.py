from dash import Dash, Input, Output, dcc, html
import plotly.graph_objects as go

try:
    from src.main import build_market_snapshot
except ImportError:
    from main import build_market_snapshot

THEMES = {
    "dark": {
        "page_bg": "#0b0f19",
        "card_bg": "#1e293b",
        "text_primary": "#f8fafc",
        "text_secondary": "#94a3b8",
        "text_muted": "#64748b",
        "border": "#334155",
        "card_border": "1px solid #334155",
        "plot_template": "plotly_dark",
        "chart_bg": "#1e293b",
        "btn_bg": "#1e293b",
        "btn_border": "1px solid #475569",
        "btn_color": "#f8fafc",
        "btn_text": "Light Mode",
    },
    "light": {
        "page_bg": "#f8fafc",
        "card_bg": "#ffffff",
        "text_primary": "#0f172a",
        "text_secondary": "#64748b",
        "text_muted": "#94a3b8",
        "border": "#e2e8f0",
        "card_border": "1px solid #e2e8f0",
        "plot_template": "plotly_white",
        "chart_bg": "#ffffff",
        "btn_bg": "#f1f5f9",
        "btn_border": "1px solid #cbd5e1",
        "btn_color": "#0f172a",
        "btn_text": "Dark Mode",
    },
}


def _extract_base_100(row):
    return row["value"] if "value" in row else row["base_100"]


def create_base_100_figure(snapshot, is_dark=True):
    """Build the Base-100 Plotly comparison figure from the shared snapshot."""
    inst_series = snapshot["instrument_base_100"]
    bm_series = snapshot["benchmark_base_100"]

    inst = snapshot["instrument"]
    bm = snapshot["benchmark"]

    dates = [row["date"] for row in inst_series]
    inst_values = [_extract_base_100(row) for row in inst_series]
    bm_values = [_extract_base_100(row) for row in bm_series]

    inst_color = "#38bdf8" if is_dark else "#2563eb"
    bm_color = "#f43f5e" if is_dark else "#dc2626"
    ref_color = "#64748b" if is_dark else "#94a3b8"
    grid_color = "#334155" if is_dark else "#e2e8f0"

    theme = THEMES["dark" if is_dark else "light"]

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=dates,
            y=inst_values,
            mode="lines+markers",
            name=f"{inst['ticker']} ({inst['name']})",
            line=dict(color=inst_color, width=3),
            marker=dict(size=6, color=inst_color),
        )
    )
    fig.add_trace(
        go.Scatter(
            x=dates,
            y=bm_values,
            mode="lines+markers",
            name=f"{bm['ticker']} ({bm['name']})",
            line=dict(color=bm_color, width=2, dash="dash"),
            marker=dict(size=5, color=bm_color),
        )
    )
    fig.add_hline(
        y=100.0,
        line_width=1,
        line_dash="dot",
        line_color=ref_color,
        annotation_text="Base 100",
        annotation_position="bottom right",
    )

    fig.update_layout(
        title="Base 100 Performance Comparison",
        xaxis=dict(title="Date", gridcolor=grid_color),
        yaxis=dict(title="Base 100", gridcolor=grid_color),
        template=theme["plot_template"],
        plot_bgcolor=theme["chart_bg"],
        paper_bgcolor=theme["chart_bg"],
        font=dict(color=theme["text_primary"]),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        margin=dict(l=40, r=40, t=60, b=40),
        hovermode="x unified",
    )
    return fig


def render_header(snapshot, is_dark):
    t = THEMES["dark" if is_dark else "light"]
    return html.Div(
        style={
            "display": "flex",
            "justifyContent": "space-between",
            "alignItems": "center",
            "borderBottom": f"2px solid {t['border']}",
            "paddingBottom": "16px",
            "marginBottom": "24px",
            "flexWrap": "wrap",
            "gap": "12px",
        },
        children=[
            html.Div(
                children=[
                    html.H1(
                        "MarketPulse Dashboard",
                        style={"margin": "0 0 8px 0", "color": t["text_primary"]},
                    ),
                    html.Div(
                        style={
                            "display": "flex",
                            "gap": "18px",
                            "color": t["text_secondary"],
                            "fontSize": "14px",
                            "flexWrap": "wrap",
                        },
                        children=[
                            html.Span(f"Provider: {snapshot['provider']}"),
                            html.Span(f"Lookback: {snapshot['lookback']}"),
                            html.Span(f"Interval: {snapshot['interval']}"),
                        ],
                    ),
                ]
            ),
            html.Button(
                t["btn_text"],
                id="theme-toggle-btn",
                n_clicks=1,
                style={
                    "backgroundColor": t["btn_bg"],
                    "color": t["btn_color"],
                    "border": t["btn_border"],
                    "padding": "8px 16px",
                    "borderRadius": "8px",
                    "cursor": "pointer",
                    "fontWeight": "600",
                },
            ),
        ],
    )


def render_kpis(snapshot, is_dark):
    t = THEMES["dark" if is_dark else "light"]
    inst = snapshot["instrument"]
    bm = snapshot["benchmark"]
    inst_ret = snapshot["instrument_return"]
    bm_ret = snapshot["benchmark_return"]
    rel_perf = snapshot["relative_performance"]

    inst_color = "#38bdf8" if is_dark else "#2563eb"
    bm_color = "#f43f5e" if is_dark else "#dc2626"
    rel_color = "#4ade80" if rel_perf >= 0 else "#f87171"

    card_style = {
        "backgroundColor": t["card_bg"],
        "padding": "20px",
        "borderRadius": "10px",
        "border": t["card_border"],
    }

    return html.Div(
        style={
            "display": "grid",
            "gridTemplateColumns": "repeat(auto-fit, minmax(260px, 1fr))",
            "gap": "20px",
            "marginBottom": "28px",
        },
        children=[
            html.Div(
                style={**card_style, "borderLeft": f"4px solid {inst_color}"},
                children=[
                    html.Div(
                        "INSTRUMENT",
                        style={"fontSize": "12px", "color": t["text_secondary"]},
                    ),
                    html.H3(
                        f"{inst['ticker']} - {inst['name']}",
                        style={"margin": "6px 0 12px 0", "color": t["text_primary"]},
                    ),
                    html.Div(
                        f"{inst_ret:+.2f}%",
                        style={
                            "fontSize": "30px",
                            "fontWeight": "700",
                            "color": inst_color,
                        },
                    ),
                    html.Div(
                        "Period return",
                        style={"fontSize": "12px", "color": t["text_muted"]},
                    ),
                ],
            ),
            html.Div(
                style={**card_style, "borderLeft": f"4px solid {bm_color}"},
                children=[
                    html.Div(
                        "BENCHMARK",
                        style={"fontSize": "12px", "color": t["text_secondary"]},
                    ),
                    html.H3(
                        f"{bm['ticker']} - {bm['name']}",
                        style={"margin": "6px 0 12px 0", "color": t["text_primary"]},
                    ),
                    html.Div(
                        f"{bm_ret:+.2f}%",
                        style={
                            "fontSize": "30px",
                            "fontWeight": "700",
                            "color": bm_color,
                        },
                    ),
                    html.Div(
                        "Period return",
                        style={"fontSize": "12px", "color": t["text_muted"]},
                    ),
                ],
            ),
            html.Div(
                style={**card_style, "borderLeft": f"4px solid {rel_color}"},
                children=[
                    html.Div(
                        "RELATIVE PERFORMANCE",
                        style={"fontSize": "12px", "color": t["text_secondary"]},
                    ),
                    html.H3(
                        f"{inst['ticker']} vs {bm['ticker']}",
                        style={"margin": "6px 0 12px 0", "color": t["text_primary"]},
                    ),
                    html.Div(
                        f"{rel_perf:+.2f} pp",
                        style={
                            "fontSize": "30px",
                            "fontWeight": "700",
                            "color": rel_color,
                        },
                    ),
                    html.Div(
                        "Instrument minus benchmark",
                        style={"fontSize": "12px", "color": t["text_muted"]},
                    ),
                ],
            ),
        ],
    )


def create_app():
    """Create the Dash application from the shared MarketPulse snapshot."""
    snapshot = build_market_snapshot()
    app = Dash(__name__, title="MarketPulse Dashboard")

    app.layout = html.Div(
        id="page-wrapper",
        style={
            "fontFamily": "Segoe UI, Inter, sans-serif",
            "backgroundColor": THEMES["dark"]["page_bg"],
            "minHeight": "100vh",
            "padding": "32px 20px",
        },
        children=[
            html.Div(
                style={"maxWidth": "1150px", "margin": "0 auto"},
                children=[
                    html.Div(
                        id="header-container",
                        children=render_header(snapshot, is_dark=True),
                    ),
                    html.Div(
                        id="kpis-container",
                        children=render_kpis(snapshot, is_dark=True),
                    ),
                    html.Div(
                        id="chart-card",
                        style={
                            "backgroundColor": THEMES["dark"]["card_bg"],
                            "padding": "20px",
                            "borderRadius": "10px",
                            "border": THEMES["dark"]["card_border"],
                        },
                        children=[
                            dcc.Graph(
                                id="base-100-comparison-chart",
                                figure=create_base_100_figure(snapshot, is_dark=True),
                                config={"displayModeBar": False},
                            )
                        ],
                    ),
                ],
            )
        ],
    )

    @app.callback(
        Output("page-wrapper", "style"),
        Output("header-container", "children"),
        Output("kpis-container", "children"),
        Output("chart-card", "style"),
        Output("base-100-comparison-chart", "figure"),
        Input("theme-toggle-btn", "n_clicks"),
        prevent_initial_call=True,
    )
    def toggle_theme(n_clicks):
        is_dark = (n_clicks % 2 == 1)
        t = THEMES["dark" if is_dark else "light"]
        page_style = {
            "fontFamily": "Segoe UI, Inter, sans-serif",
            "backgroundColor": t["page_bg"],
            "minHeight": "100vh",
            "padding": "32px 20px",
        }
        chart_style = {
            "backgroundColor": t["card_bg"],
            "padding": "20px",
            "borderRadius": "10px",
            "border": t["card_border"],
        }
        return (
            page_style,
            render_header(snapshot, is_dark),
            render_kpis(snapshot, is_dark),
            chart_style,
            create_base_100_figure(snapshot, is_dark=is_dark),
        )

    return app


def main():
    app = create_app()
    print("MarketPulse Dashboard running on http://127.0.0.1:8050")
    app.run(debug=False, host="127.0.0.1", port=8050)


if __name__ == "__main__":
    main()
