def generate_insights(df, chart_type, x_col, y_col):

    insights = []

    if chart_type == "line":
        insights.append(f"Trend of {y_col} over {x_col} is shown.")
        
        if df[y_col].iloc[-1] > df[y_col].iloc[0]:
            insights.append(f"{y_col} is increasing over time.")
        else:
            insights.append(f"{y_col} is decreasing over time.")

    elif chart_type == "bar":
        max_val = df[y_col].max()
        min_val = df[y_col].min()

        max_cat = df[df[y_col] == max_val][x_col].values[0]
        min_cat = df[df[y_col] == min_val][x_col].values[0]

        insights.append(f"{max_cat} has highest {y_col}.")
        insights.append(f"{min_cat} has lowest {y_col}.")

    elif chart_type == "pie":
        insights.append(f"Distribution of {y_col} across {x_col} is shown.")

    elif chart_type == "card":
        total = df[x_col].sum()
        insights.append(f"Total {x_col} is {total}.")

    else:
        insights.append("Basic data table is displayed.")

    return insights