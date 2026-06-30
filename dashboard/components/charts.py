import plotly.express as px
import plotly.graph_objects as go


# =====================================================
# Bar Chart
# =====================================================

def bar(df, x, y, title=""):

    fig = px.bar(

        df,

        x=x,

        y=y,

        color=y,

        text_auto=".2f",

        template="plotly_dark",

        title=title,

    )

    fig.update_layout(

        height=500,

        xaxis_title="",

        yaxis_title="",

        margin=dict(

            l=20,

            r=20,

            t=50,

            b=20,

        ),

        coloraxis_showscale=False,

    )

    return fig


# =====================================================
# Scatter / Bubble
# =====================================================

def scatter(

    df,

    x,

    y,

    size,

    color,

    title="",

):

    fig = px.scatter(

        df,

        x=x,

        y=y,

        size=size,

        color=color,

        hover_name="Narrative",

        text="Narrative",

        template="plotly_dark",

        title=title,

        size_max=60,

    )

    fig.update_traces(

        textposition="top center"

    )

    fig.update_layout(

        height=650,

        margin=dict(

            l=20,

            r=20,

            t=50,

            b=20,

        )

    )

    return fig


# =====================================================
# Treemap
# =====================================================

def treemap(

    df,

    value,

    color,

    title="",

):

    fig = px.treemap(

        df,

        path=[

            px.Constant("Narratives"),

            "Narrative"

        ],

        values=value,

        color=color,

        color_continuous_scale="Turbo",

        template="plotly_dark",

        title=title,

    )

    fig.update_layout(

        height=650

    )

    return fig


# =====================================================
# Sunburst
# =====================================================

def sunburst(

    df,

    value,

    color,

    title="",

):

    fig = px.sunburst(

        df,

        path=[

            px.Constant("Narratives"),

            "Narrative"

        ],

        values=value,

        color=color,

        color_continuous_scale="Turbo",

        template="plotly_dark",

        title=title,

    )

    fig.update_layout(

        height=650

    )

    return fig


# =====================================================
# Heatmap
# =====================================================

def heatmap(

    df,

    x,

    y,

    z,

    title="",

):

    fig = px.density_heatmap(

        df,

        x=x,

        y=y,

        z=z,

        color_continuous_scale="Turbo",

        template="plotly_dark",

        title=title,

    )

    fig.update_layout(

        height=600

    )

    return fig


# =====================================================
# Gauge
# =====================================================

def gauge(

    value,

    title="Score",

):

    fig = go.Figure(

        go.Indicator(

            mode="gauge+number",

            value=value,

            title={"text": title},

            gauge={

                "axis": {

                    "range": [0, 100]

                },

                "bar": {

                    "thickness": 0.4

                },

            },

        )

    )

    fig.update_layout(

        template="plotly_dark",

        height=350,

    )

    return fig
