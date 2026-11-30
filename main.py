
import tkinter as tk
from tkinter import ttk
import pandas as pd

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from bus_delays import show_bus_delays
from journey_direction import show_journey_direction
from day_of_week import show_day_of_week
from time_of_day import show_time_of_day


def main():
    # Load the CSV file
    data = pd.read_csv(
        "personal public transport.csv",
        encoding="utf-8-sig",
        sep=None,
        engine="python"
    )

    data.columns = data.columns.str.strip()

    data["expected_bus_arrival_time"] = pd.to_datetime(
        data["expected_bus_arrival_time"], format="mixed"
    )

    data["actual_arrival_time"] = pd.to_datetime(
        data["actual_arrival_time"], format="mixed"
    )

    data["duration_of_trip(min)"] = pd.to_numeric(
        data["duration_of_trip(min)"], errors="coerce"
    )

    data = data.dropna(subset=[
        "expected_bus_arrival_time",
        "actual_arrival_time",
        "duration_of_trip(min)"
    ])

    root = tk.Tk()
    root.title("Bus Travel Times")
    root.geometry("800x500")

    notebook = ttk.Notebook(root)
    notebook.pack(expand=True, fill="both")

    # Tab 1 - Bus Delays
    frame1 = ttk.Frame(notebook)

    label1 = ttk.Label(
        frame1,
        text="How early or late do buses arrive compared with their scheduled times?"
    )
    label1.pack(pady=10)

    fig1 = Figure(figsize=(7, 3))
    ax1 = fig1.add_subplot(111)

    show_bus_delays(ax1, data)

    canvas1 = FigureCanvasTkAgg(fig1, master=frame1)
    canvas1.draw()
    canvas1.get_tk_widget().pack(fill="both", expand=True)

    # Tab 2 - Journey Direction
    frame2 = ttk.Frame(notebook)

    label2 = ttk.Label(
        frame2,
        text="Which direction has the longest average journey duration?"
    )
    label2.pack(pady=10)

    fig2 = Figure(figsize=(7, 3))
    ax2 = fig2.add_subplot(111)

    show_journey_direction(ax2, data)

    canvas2 = FigureCanvasTkAgg(fig2, master=frame2)
    canvas2.draw()
    canvas2.get_tk_widget().pack(fill="both", expand=True)

    # Tab 3 - Day of the Week
    frame3 = ttk.Frame(notebook)

    label3 = ttk.Label(
        frame3,
        text="Do journey times change depending on the day of the week?"
    )
    label3.pack(pady=10)

    fig3 = Figure(figsize=(7, 3))
    ax3 = fig3.add_subplot(111)

    show_day_of_week(ax3, data)

    canvas3 = FigureCanvasTkAgg(fig3, master=frame3)
    canvas3.draw()
    canvas3.get_tk_widget().pack(fill="both", expand=True)

    # Tab 4 - Time of Day
    frame4 = ttk.Frame(notebook)

    label4 = ttk.Label(
        frame4,
        text="Are bus journeys longer at certain times of the day?"
    )
    label4.pack(pady=10)

    fig4 = Figure(figsize=(7, 3))
    ax4 = fig4.add_subplot(111)

    show_time_of_day(ax4, data)

    canvas4 = FigureCanvasTkAgg(fig4, master=frame4)
    canvas4.draw()
    canvas4.get_tk_widget().pack(fill="both", expand=True)

    # Add tabs to the notebook
    notebook.add(frame1, text="Bus Delays")
    notebook.add(frame2, text="Journey Direction")
    notebook.add(frame3, text="Day of the Week")
    notebook.add(frame4, text="Time of Day")

    root.mainloop()


if __name__ == "__main__":
    main()
