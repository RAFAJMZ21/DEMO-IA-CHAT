import base64
import io

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def chart_bars(labels: list[str], values: list[float], title: str) -> str:
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(labels, values, color="#2563eb")
    ax.set_title(title)
    ax.tick_params(axis="x", rotation=45)
    plt.tight_layout()
    return _fig_to_base64(fig)


def chart_line(labels: list[str], values: list[float], title: str) -> str:
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(labels, values, marker="o", color="#16a34a")
    ax.set_title(title)
    ax.tick_params(axis="x", rotation=45)
    plt.tight_layout()
    return _fig_to_base64(fig)


def chart_pie(labels: list[str], values: list[float], title: str) -> str:
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(values, labels=labels, autopct="%1.1f%%", startangle=90)
    ax.set_title(title)
    plt.tight_layout()
    return _fig_to_base64(fig)


def _fig_to_base64(fig) -> str:
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=100, bbox_inches="tight")
    plt.close(fig)
    buf.seek(0)
    return base64.b64encode(buf.read()).decode()
