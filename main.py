import pandas
import plotly.express as plotly
from pandas import DataFrame


def dataset_prepare() -> DataFrame:
    URL = "https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2019/2019-08-20/nuclear_explosions.csv"
    dataframe = pandas.read_csv(URL)

    def map_p(p):
        p = str(p).upper()
        if any(x in p for x in ["WR", "COMBAT", "ME"]):
            return "Weaponry & Combat"
        if any(x in p for x in ["WE", "SE", "SSE", "SAM", "SB"]):
            return "Safety & Effects"
        if any(x in p for x in ["PNE", "TRANSP", "FMS"]):
            return "Civilian & Scientific"
        return "Unknown"

    dataframe["purpose_category"] = dataframe["purpose"].apply(map_p)
    dataframe[["yield_upper", "yield_lower"]] = dataframe[
        ["yield_upper", "yield_lower"]
    ].fillna(0)

    return dataframe[dataframe["purpose_category"] != "Unknown"].copy()  # type: ignore


def discover_correlations(dataframe: DataFrame):
    cols_to_use = [
        "year",
        "yield_upper",
        "depth",
        "country",
        "type",
        "purpose_category",
    ]
    df_subset = dataframe[cols_to_use].copy()

    df_subset["yield_upper"] = pandas.to_numeric(
        df_subset["yield_upper"], errors="coerce"
    ).fillna(0)
    df_subset["depth"] = pandas.to_numeric(df_subset["depth"], errors="coerce").fillna(
        0
    )

    df_encoded = pandas.get_dummies(
        df_subset, columns=["country", "type", "purpose_category"], dtype=float
    )

    corr_matrix = df_encoded.corr()

    fig = plotly.imshow(
        corr_matrix,
        aspect="auto",
        color_continuous_scale="RdBu_r",
        zmin=-1,
        zmax=1,
        title="Extended Correlation Heatmap (Including Categoricals)",
        template="plotly_dark",
    )

    fig.update_layout(width=1000, height=1000, xaxis_tickangle=-45)

    fig.write_image("./frames/correlation_heatmap.png")


def det_histogram(dataframe):
    fig = plotly.histogram(
        dataframe,
        x="year",
        histnorm="density",
        title="Nuclear Explosions Over Time",
        template="plotly_dark",
    )
    fig.update_layout(xaxis_title="Year", yaxis_title="Density")
    fig.write_image("./frames/nuclear_explosions_over_time.png")


def exp_per_country(dataframe):
    """one bar for each country, bars should be ordered by explosion count desc"""
    country_counts = dataframe["country"].value_counts()
    fig = plotly.bar(
        x=country_counts.index,
        y=country_counts.values,
        title="Nuclear Explosions by Country",
        template="plotly_dark",
    )
    fig.update_layout(xaxis_title="Country", yaxis_title="Number of Explosions")
    fig.write_image("./frames/nuclear_explosions_by_country.png")


def det_purpose(dataframe: DataFrame):
    color_map = {
        "Weaponry & Combat": "#D7191C",
        "Civilian & Scientific": "#2C7BB6",
        "Safety & Effects": "#4DAF4A",
    }

    purposes = dataframe["purpose_category"].unique()
    num_bins = int(dataframe["year"].max() - dataframe["year"].min() + 1)

    df_total = dataframe.copy()
    df_total["display_group"] = "Total Explosions"

    for purpose in purposes:
        title = f"Explosion Count: {purpose} vs. Total"
        df_specific = dataframe[dataframe["purpose_category"] == purpose].copy()
        specific_label = f"Purpose: {purpose}"
        df_specific["display_group"] = specific_label

        df_plot = pandas.concat([df_total, df_specific])

        fig = plotly.histogram(
            df_plot,
            x="year",
            color="display_group",
            barmode="overlay",
            category_orders={"display_group": ["Total Explosions", specific_label]},
            color_discrete_map={
                "Total Explosions": "#888888",
                specific_label: color_map.get(str(purpose), "#000000"),
            },
            nbins=num_bins,
            title=title,
            template="plotly_dark",
        )

        fig.update_traces(opacity=1.0, marker_line_width=0)
        fig.update_layout(yaxis_title="Number of Explosions", xaxis_title="Year")

        safe_filename = (
            title.replace(":", "").replace(" ", "_").replace(".", "").lower()
        )
        fig.write_image(f"./frames/{safe_filename}.png")


def exp_since_1996(dataframe: DataFrame):
    df_recent = dataframe[dataframe["year"] >= 1996].copy()

    if df_recent.empty:
        return

    recent_counts = df_recent["country"].value_counts().reset_index()
    recent_counts.columns = ["country", "count"]

    fig = plotly.bar(
        recent_counts,
        x="country",
        y="count",
        color="country",
        title="Nuclear Explosions by Country (Since 1996)",
        template="plotly_dark",
        text_auto=True,
    )

    fig.update_layout(
        xaxis_title="Country", yaxis_title="Number of Explosions", showlegend=False
    )

    fig.write_image("./frames/explosions_since_1996.png")


dataframe = dataset_prepare()
discover_correlations(dataframe)

# total_1960 = dataframe[dataframe["year"] == 1960]
# france_1960 = dataframe[(dataframe["country"] == "FRANCE") & (dataframe["year"] == 1960)]

det_histogram(dataframe)
exp_per_country(dataframe)
det_purpose(dataframe)
exp_since_1996(dataframe)
