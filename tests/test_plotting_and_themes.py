import matplotlib
import pytest

matplotlib.use("Agg")


@pytest.fixture(autouse=True)
def reset_matplotlib_state():
    import matplotlib.pyplot as plt

    original = plt.rcParams.copy()
    yield
    plt.close("all")
    plt.rcParams.update(original)


def test_dataframe_and_pyplot_render():
    import plotverse as pv

    df = pv.DataFrame({"x": [1, 2, 3, 4], "y": [2, 4, 6, 8]})
    fig, ax = pv.plt_subplots()
    ax.plot(df["x"], df["y"])
    ax.set_title("Line Test")
    fig.canvas.draw()
    assert ax.get_title() == "Line Test"
    assert len(ax.lines) == 1


def test_seaborn_heatmap_render():
    import plotverse as pv

    df = pv.DataFrame({"x": [1, 2, 3, 4], "y": [4, 5, 6, 8]})
    fig, ax = pv.plt_subplots()
    returned_ax = pv.sns_heatmap(df.corr(), annot=True, ax=ax)
    fig.canvas.draw()
    assert returned_ax is ax
    assert len(ax.collections) == 1


def test_dark_mode_and_light_mode_switching():
    import plotverse as pv
    from plotverse.theme import dark_mode, light_mode

    dark_mode()
    assert pv.plt_rcParams["figure.facecolor"] == "black"
    assert pv.plt_rcParams["axes.facecolor"] == "black"
    assert pv.plt_rcParams["text.color"] == "white"
    assert pv.plt_rcParams["axes.grid"] is True

    light_mode()
    assert pv.plt_rcParams["figure.facecolor"] == "white"
    assert pv.plt_rcParams["axes.facecolor"] == "white"
    assert pv.plt_rcParams["axes.grid"] is True
