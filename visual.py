
import matplotlib.pyplot as plt


def plot_reviews_per_park_pie(counts):
    labels = []
    values = []

    for park in counts:
        labels.append(park)
        values.append(counts[park])

    plt.figure()
    plt.pie(values, labels=labels, autopct="%1.1f%%")
    plt.title("Number of Reviews per Park")
    plt.show()


def plot_top_10_locations_bar(data, park_name):
    labels = []
    values = []

    for loc in data:
        labels.append(loc)
        values.append(data[loc])

    plt.figure()
    plt.bar(labels, values)
    plt.xticks(rotation=45, ha="right")
    plt.title("Top 10 Locations by Average Rating - " + park_name)
    plt.ylabel("Average Rating")
    plt.tight_layout()
    plt.show()


def plot_avg_rating_by_month_bar(data, park_name):

    month_names = {
        "01": "Jan", "02": "Feb", "03": "Mar", "04": "Apr",
        "05": "May", "06": "Jun", "07": "Jul", "08": "Aug",
        "09": "Sep", "10": "Oct", "11": "Nov", "12": "Dec"
    }

    labels = []
    values = []

    for m in data:
        if m in month_names:
            labels.append(month_names[m])
        else:
            labels.append(m)
        values.append(data[m])

    plt.figure()
    plt.bar(labels, values)
    plt.title("Average Rating by Month - " + park_name)
    plt.ylabel("Average Rating")
    plt.tight_layout()
    plt.show()