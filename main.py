############ Imports ##############
import vizro.plotly.express as px
import vizro.models as vm
from vizro.models.types import capture
from vizro import Vizro
import pandas as pd
from vizro.managers import data_manager


####### Function definitions ######
@capture("graph")
def main_subs_line_chart(data_frame: pd.DataFrame):
    date_cols = [c for c in data_frame.columns if c.startswith("20")]
    melted = data_frame.melt(
        id_vars=["package_category_expanded"],
        value_vars=date_cols,
        var_name="date",
        value_name="num_subscribers",
    )
    melted["date"] = pd.to_datetime(melted["date"])
    melted = melted.sort_values("date")
    fig = px.line(
        melted,
        x="date",
        y="num_subscribers",
        color="package_category_expanded",
        markers=True,
    )
    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Number of Subscribers",
        legend_title="Package Category",
    )
    return fig


@capture("graph")
def topping_subs_line_chart(data_frame: pd.DataFrame):
    id_cols = ["package_category_expanded", "package_is_recurring", "package_is_annual"]
    date_cols = [c for c in data_frame.columns if c.startswith("20")]
    melted = data_frame.melt(
        id_vars=id_cols,
        value_vars=date_cols,
        var_name="date",
        value_name="num_subscribers",
    )
    melted["date"] = pd.to_datetime(melted["date"])
    melted = melted.sort_values("date")
    melted["label"] = (
        melted["package_category_expanded"]
        + " | "
        + melted["package_is_recurring"].map({True: "Recurring", False: "One-time"})
        + " | "
        + melted["package_is_annual"].map({True: "Annual", False: "Non-annual"})
    )
    fig = px.line(
        melted,
        x="date",
        y="num_subscribers",
        color="label",
        markers=True,
    )
    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Number of Subscribers",
        legend_title="Topping (Category | Recurring | Annual)",
    )
    return fig


@capture("graph")
def topping_outflow_line_chart(data_frame: pd.DataFrame):
    id_cols = ["package_category_expanded", "package_is_recurring", "package_is_annual"]
    date_cols = [c for c in data_frame.columns if c.startswith("20")]
    melted = data_frame.melt(
        id_vars=id_cols, value_vars=date_cols, var_name="date", value_name="outflow"
    )
    melted["date"] = pd.to_datetime(melted["date"])
    melted = melted.sort_values("date")
    melted["label"] = (
        melted["package_category_expanded"]
        + " | "
        + melted["package_is_recurring"].map({True: "Recurring", False: "One-time"})
        + " | "
        + melted["package_is_annual"].map({True: "Annual", False: "Non-annual"})
    )
    fig = px.line(melted, x="date", y="outflow", color="label", markers=True)
    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Outflow (Churned Subscribers)",
        legend_title="Topping (Category | Recurring | Annual)",
    )
    return fig


@capture("graph")
def topping_inflow_line_chart(data_frame: pd.DataFrame):
    id_cols = ["package_category_expanded", "package_is_recurring", "package_is_annual"]
    date_cols = [c for c in data_frame.columns if c.startswith("20")]
    melted = data_frame.melt(
        id_vars=id_cols, value_vars=date_cols, var_name="date", value_name="inflow"
    )
    melted["date"] = pd.to_datetime(melted["date"])
    melted = melted.sort_values("date")
    melted["label"] = (
        melted["package_category_expanded"]
        + " | "
        + melted["package_is_recurring"].map({True: "Recurring", False: "One-time"})
        + " | "
        + melted["package_is_annual"].map({True: "Annual", False: "Non-annual"})
    )
    fig = px.line(melted, x="date", y="inflow", color="label", markers=True)
    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Inflow (New Subscribers)",
        legend_title="Topping (Category | Recurring | Annual)",
    )
    return fig


@capture("graph")
def main_rev_line_chart(data_frame: pd.DataFrame):
    date_cols = [c for c in data_frame.columns if c.startswith("20")]
    melted = data_frame.melt(
        id_vars=["package_category_expanded"],
        value_vars=date_cols,
        var_name="date",
        value_name="total_revenue",
    )
    melted["date"] = pd.to_datetime(melted["date"])
    melted = melted.sort_values("date")
    fig = px.line(
        melted,
        x="date",
        y="total_revenue",
        color="package_category_expanded",
        markers=True,
    )
    fig.update_layout(
        xaxis_title="Date", yaxis_title="Total Revenue", legend_title="Package Category"
    )
    return fig


@capture("graph")
def topping_rev_line_chart(data_frame: pd.DataFrame):
    id_cols = ["package_category_expanded", "package_is_recurring", "package_is_annual"]
    date_cols = [c for c in data_frame.columns if c.startswith("20")]
    melted = data_frame.melt(
        id_vars=id_cols,
        value_vars=date_cols,
        var_name="date",
        value_name="total_revenue",
    )
    melted["date"] = pd.to_datetime(melted["date"])
    melted = melted.sort_values("date")
    melted["label"] = (
        melted["package_category_expanded"]
        + " | "
        + melted["package_is_recurring"].map({True: "Recurring", False: "One-time"})
        + " | "
        + melted["package_is_annual"].map({True: "Annual", False: "Non-annual"})
    )
    fig = px.line(
        melted,
        x="date",
        y="total_revenue",
        color="label",
        markers=True,
    )
    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Total Revenue",
        legend_title="Topping (Category | Recurring | Annual)",
    )
    return fig


####### Data Manager Settings #####
data_manager["main_pkg_num_subs"] = pd.read_csv(
    "data/main_package_analysis_num_subs.csv"
)
data_manager["main_pkg_revenue"] = pd.read_csv(
    "data/main_package_analysis_total_revenue.csv"
)
data_manager["topping_num_subs"] = pd.read_csv("data/topping_analysis_num_subs.csv")
data_manager["topping_revenue"] = pd.read_csv("data/topping_analysis_total_revenue.csv")
data_manager["topping_inflow"] = pd.read_csv("data/topping_analysis_inflow.csv")
data_manager["topping_outflow"] = pd.read_csv("data/topping_analysis_outflow.csv")

########### Model code ############
dashboard = vm.Dashboard(
    pages=[
        vm.Page(
            components=[
                vm.Graph(
                    id="main_subs_line",
                    figure=main_subs_line_chart(data_frame="main_pkg_num_subs"),
                    title="Number of Subscribers by Package Category",
                )
            ],
            title="Main Package - Subscribers",
            layout=vm.Grid(grid=[[0]]),
            controls=[
                vm.Filter(
                    id="main_pkg_category_1",
                    column="package_category_expanded",
                    selector=vm.Dropdown(multi=True),
                    show_in_url=True,
                )
            ],
        ),
        vm.Page(
            components=[
                vm.Graph(
                    id="main_rev_line",
                    figure=main_rev_line_chart(data_frame="main_pkg_revenue"),
                    title="Total Revenue by Package Category",
                )
            ],
            title="Main Package - Revenue",
            layout=vm.Grid(grid=[[0]]),
            controls=[
                vm.Filter(
                    id="main_pkg_category_2",
                    column="package_category_expanded",
                    selector=vm.Dropdown(multi=True),
                    show_in_url=True,
                )
            ],
        ),
        vm.Page(
            components=[
                vm.Graph(
                    id="top_subs_line",
                    figure=topping_subs_line_chart(data_frame="topping_num_subs"),
                    title="Topping Subscribers Over Time",
                )
            ],
            title="Topping - Subscribers",
            layout=vm.Grid(grid=[[0]]),
            controls=[
                vm.Filter(
                    id="top_pkg_category_1",
                    column="package_category_expanded",
                    selector=vm.Dropdown(multi=True),
                    show_in_url=True,
                ),
                vm.Filter(
                    id="top_recurring_1",
                    column="package_is_recurring",
                    show_in_url=True,
                ),
                vm.Filter(
                    id="top_annual_1", column="package_is_annual", show_in_url=True
                ),
            ],
        ),
        vm.Page(
            components=[
                vm.Graph(
                    id="top_rev_line",
                    figure=topping_rev_line_chart(data_frame="topping_revenue"),
                    title="Topping Revenue Over Time",
                )
            ],
            title="Topping - Revenue",
            layout=vm.Grid(grid=[[0]]),
            controls=[
                vm.Filter(
                    id="top_pkg_category_2",
                    column="package_category_expanded",
                    selector=vm.Dropdown(multi=True),
                    show_in_url=True,
                ),
                vm.Filter(
                    id="top_recurring_2",
                    column="package_is_recurring",
                    show_in_url=True,
                ),
                vm.Filter(
                    id="top_annual_2", column="package_is_annual", show_in_url=True
                ),
            ],
        ),
        vm.Page(
            components=[
                vm.Graph(
                    id="top_inflow_line",
                    figure=topping_inflow_line_chart(data_frame="topping_inflow"),
                    title="Topping Inflow Over Time",
                ),
            ],
            title="Topping - Inflow",
            layout=vm.Grid(grid=[[0]]),
            controls=[
                vm.Filter(
                    id="top_pkg_category_3",
                    column="package_category_expanded",
                    selector=vm.Dropdown(multi=True),
                    show_in_url=True,
                ),
                vm.Filter(
                    id="top_recurring_3",
                    column="package_is_recurring",
                    show_in_url=True,
                ),
                vm.Filter(
                    id="top_annual_3", column="package_is_annual", show_in_url=True
                ),
            ],
        ),
        vm.Page(
            components=[
                vm.Graph(
                    id="top_outflow_line",
                    figure=topping_outflow_line_chart(data_frame="topping_outflow"),
                    title="Topping Outflow Over Time",
                ),
            ],
            title="Topping - Outflow",
            layout=vm.Grid(grid=[[0]]),
            controls=[
                vm.Filter(
                    id="top_pkg_category_4",
                    column="package_category_expanded",
                    selector=vm.Dropdown(multi=True),
                    show_in_url=True,
                ),
                vm.Filter(
                    id="top_recurring_4",
                    column="package_is_recurring",
                    show_in_url=True,
                ),
                vm.Filter(
                    id="top_annual_4", column="package_is_annual", show_in_url=True
                ),
            ],
        ),
        vm.Page(
            components=[
                vm.Graph(
                    id="top_inflow_side",
                    figure=topping_inflow_line_chart(data_frame="topping_inflow"),
                    title="Topping Inflow Over Time",
                ),
                vm.Graph(
                    id="top_outflow_side",
                    figure=topping_outflow_line_chart(data_frame="topping_outflow"),
                    title="Topping Outflow Over Time",
                ),
            ],
            title="Topping - Inflow vs Outflow",
            layout=vm.Grid(grid=[[0, 1]]),
            controls=[
                vm.Filter(
                    id="top_pkg_category_5",
                    column="package_category_expanded",
                    selector=vm.Dropdown(multi=True),
                    show_in_url=True,
                ),
                vm.Filter(
                    id="top_recurring_5",
                    column="package_is_recurring",
                    show_in_url=True,
                ),
                vm.Filter(
                    id="top_annual_5", column="package_is_annual", show_in_url=True
                ),
            ],
        ),
    ],
    navigation=vm.Navigation(
        pages={
            "Main Package": ["Main Package - Subscribers", "Main Package - Revenue"],
            "Toppings": [
                "Topping - Subscribers",
                "Topping - Revenue",
                "Topping - Inflow",
                "Topping - Outflow",
                "Topping - Inflow vs Outflow",
            ],
        }
    ),
    theme="vizro_dark",
    title="Telecom Package Analytics",
)

app = Vizro().build(dashboard)
if __name__ == "__main__":
    app.run(debug=True, port=8050)
