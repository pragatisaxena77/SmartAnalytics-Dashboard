import pandas as pd

def generate_charts(df):

    charts = []
    used = set()  # 🔥 avoid duplicates

    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
    cat_cols = df.select_dtypes(include=['object']).columns.tolist()

    # ✅ Smart date detection
    date_cols = []
    for col in df.columns:
        try:
            df[col] = pd.to_datetime(df[col])
            date_cols.append(col)
        except:
            continue

    # ================= LINE & AREA =================
    for date in date_cols:
        for num in numeric_cols:
            key = (date, num)
            if key not in used:
                charts.append(("line", date, num))
                charts.append(("area", date, num))
                used.add(key)

    # ================= BAR & COLUMN =================
    for cat in cat_cols:
        for num in numeric_cols:

            # skip too many categories (avoid messy charts)
            if df[cat].nunique() > 20:
                continue

            key = (cat, num)

            if key not in used:
                charts.append(("bar", cat, num))
                charts.append(("column", cat, num))
                used.add(key)

    # ================= PIE =================
    for cat in cat_cols:
        if 2 <= df[cat].nunique() <= 6:
            for num in numeric_cols:
                charts.append(("pie", cat, num))
                break  # only one numeric

    # ================= SCATTER =================
    if len(numeric_cols) >= 2:
        for i in range(len(numeric_cols)-1):
            charts.append(("scatter", numeric_cols[i], numeric_cols[i+1]))

    # ================= TUBE =================
    for cat in cat_cols:
        if 2 <= df[cat].nunique() <= 10:
            for num in numeric_cols:
                charts.append(("tube", cat, num))
                break

    # ================= CARD =================
    for num in numeric_cols:
        charts.append(("card", num, None))

    # ================= TABLE =================
    for cat in cat_cols:
        charts.append(("table", cat, None))
        break

    return charts