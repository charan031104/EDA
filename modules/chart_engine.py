import plotly.express as px
from modules.data_engine import get_col_type

def build_visualization(cur_chart, df_plot, x_c, y_c, color_arg, has_y_act, has_col_act, cur_title, cur_trend):
    fig = None
    if cur_chart == "Bar Chart":
        if not has_y_act:
            val_counts = df_plot[x_c].value_counts().reset_index()
            val_counts.columns = [x_c, "Frequency"]
            fig = px.bar(
                val_counts,
                x=x_c,
                y="Frequency",
                text="Frequency",
                title=cur_title,
                color=x_c,
                barmode='group'
            )
        else:
            group_cols = [x_c] + ([color_arg] if (color_arg and color_arg != x_c) else [])
            agg_df = df_plot.groupby(group_cols, as_index=False)[y_c].sum()
            color_param = color_arg if has_col_act else (x_c if get_col_type(df_plot[x_c]) == "Categorical" else None)
            fig = px.bar(
                agg_df,
                x=x_c,
                y=y_c,
                color=color_param,
                barmode='group',
                text_auto='.2f',
                title=cur_title
            )

    elif cur_chart == "Horizontal Bar Chart":
        if not has_y_act:
            val_counts = df_plot[x_c].value_counts().reset_index()
            val_counts.columns = [x_c, "Frequency"]
            fig = px.bar(
                val_counts,
                x="Frequency",
                y=x_c,
                orientation='h',
                barmode='group',
                text="Frequency",
                title=cur_title,
                color=x_c
            )
        else:
            group_cols = [x_c] + ([color_arg] if (color_arg and color_arg != x_c) else [])
            agg_df = df_plot.groupby(group_cols, as_index=False)[y_c].sum()
            color_param = color_arg if has_col_act else (x_c if get_col_type(df_plot[x_c]) == "Categorical" else None)
            fig = px.bar(
                agg_df,
                x=y_c,
                y=x_c,
                color=color_param,
                orientation='h',
                barmode='group',
                text_auto='.2f',
                title=cur_title
            )

    elif cur_chart == "Pie Chart":
        if not has_y_act:
            val_counts = df_plot[x_c].value_counts().reset_index().head(12)
            val_counts.columns = [x_c, "Count"]
            fig = px.pie(
                val_counts,
                names=x_c,
                values="Count",
                hole=0.45,
                title=cur_title
            )
        else:
            fig = px.pie(
                df_plot,
                names=x_c,
                values=y_c,
                hole=0.45,
                title=cur_title
            )

    elif cur_chart == "Box Plot":
        if not has_y_act:
            fig = px.box(
                df_plot,
                y=x_c,
                points="all",
                title=cur_title
            )
        else:
            fig = px.box(
                df_plot,
                x=x_c,
                y=y_c,
                color=color_arg if has_col_act else (x_c if get_col_type(df_plot[x_c]) == "Categorical" else None),
                points="outliers",
                title=cur_title
            )

    elif cur_chart == "Line Chart":
        sort_df = df_plot.sort_values(by=x_c) if x_c in df_plot.columns else df_plot
        fig = px.line(
            sort_df,
            x=x_c,
            y=y_c if has_y_act else x_c,
            color=color_arg,
            title=cur_title
        )

    elif cur_chart == "Trend Line":
        fig = px.scatter(
            df_plot,
            x=x_c,
            y=y_c if has_y_act else x_c,
            color=color_arg,
            trendline="ols",
            title=cur_title,
            opacity=0.85
        )
        fig.update_traces(marker=dict(size=9, line=dict(width=0.8, color='rgba(255,255,255,0.7)')))

    elif cur_chart == "Scatter Plot":
        trend_arg = "ols" if cur_trend else None
        fig = px.scatter(
            df_plot,
            x=x_c,
            y=y_c if has_y_act else x_c,
            color=color_arg,
            trendline=trend_arg,
            title=cur_title,
            opacity=0.85
        )
        fig.update_traces(marker=dict(size=9, line=dict(width=0.8, color='rgba(255,255,255,0.7)')))

    elif cur_chart == "Histogram":
        if not has_y_act:
            fig = px.histogram(
                df_plot,
                x=x_c,
                marginal="box",
                color=color_arg,
                title=cur_title,
                opacity=0.85
            )
        else:
            fig = px.histogram(
                df_plot,
                x=x_c,
                y=y_c,
                color=color_arg,
                barmode="overlay",
                title=cur_title,
                opacity=0.85
            )
    return fig
