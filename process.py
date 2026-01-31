"""
This module is responsible for processing the data.  It will largely contain functions that will recieve the overall dataset and 
perfrom necessary processes in order to provide the desired result in the desired format.
It is likely that most sections will require functions to be placed in this module.
"""


import csv


def load_reviews(file_path):
    reviews = []
    with open(file_path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)

        for row in reader:

            review = {
                "id": row[0].strip(),
                "rating": row[1].strip(),
                "year_month": row[2].strip(),
                "location": row[3].strip(),
                "park": row[4].strip(),
            }
            reviews.append(review)

    return reviews


def _same_text(a, b):
    return a.strip().lower() == b.strip().lower()


def get_reviews_by_park(reviews, park_name):
    result = []
    for r in reviews:
        if _same_text(r["park"], park_name):
            result.append(r)
    return result


def count_reviews_by_park_and_location(reviews, park_name, location):
    count = 0
    for r in reviews:
        if _same_text(r["park"], park_name) and _same_text(r["location"], location):
            count += 1
    return count


def average_score_by_park_and_year(reviews, park_name, year):
    total = 0
    count = 0

    for r in reviews:
        if _same_text(r["park"], park_name):

            ym = r["year_month"]
            if len(ym) >= 4 and ym[0:4] == str(year).strip():

                if r["rating"].isdigit():
                    total += int(r["rating"])
                    count += 1

    if count == 0:
        return None

    avg = total / count

    return format(avg, ".2f")

def count_reviews_per_park(reviews):
    counts = {}
    for r in reviews:
        park = r["park"]
        if park not in counts:
            counts[park] = 0
        counts[park] += 1
    return counts


def top_10_locations_by_avg_rating_for_park(reviews, park_name):

    data = {}

    for r in reviews:
        if _same_text(r["park"], park_name):
            loc = r["location"]
            if r["rating"].isdigit():
                rating = int(r["rating"])

                if loc not in data:
                    data[loc] = []
                data[loc].append(rating)

    if len(data) == 0:
        return {}


    averages = {}
    for loc in data:
        vals = data[loc]
        total = 0
        for v in vals:
            total += v
        avg = total / len(vals)
        averages[loc] = avg


    items = []
    for loc in averages:
        items.append([loc, averages[loc]])


    items.sort(key=_sort_second_desc)


    top10 = {}
    i = 0
    while i < len(items) and i < 10:
        loc = items[i][0]
        top10[loc] = items[i][1]
        i += 1

    return top10


def _sort_second_desc(item):

    return -item[1]


def avg_rating_by_month_for_park(reviews, park_name):

    month_data = {}

    for r in reviews:
        if _same_text(r["park"], park_name):
            ym = r["year_month"]
            parts = ym.split("-")
            if len(parts) == 2:
                month_text = parts[1].strip()


                if month_text.isdigit():
                    m = int(month_text)
                    if 1 <= m <= 12:
                        month = str(m).zfill(2)

                        if r["rating"].isdigit():
                            rating = int(r["rating"])

                            if month not in month_data:
                                month_data[month] = []
                            month_data[month].append(rating)

    if len(month_data) == 0:
        return {}


    month_avg = {}
    for month in month_data:
        vals = month_data[month]
        total = 0
        for v in vals:
            total += v
        month_avg[month] = total / len(vals)

    ordered = {}
    m = 1
    while m <= 12:
        key = str(m).zfill(2)
        if key in month_avg:
            ordered[key] = month_avg[key]
        m += 1

    return ordered


def average_score_per_park_by_location(reviews):

    data = {}

    for r in reviews:
        park = r["park"]
        loc = r["location"]

        if r["rating"].isdigit():
            rating = int(r["rating"])

            if park not in data:
                data[park] = {}
            if loc not in data[park]:
                data[park][loc] = []
            data[park][loc].append(rating)

    result = {}
    for park in data:
        result[park] = {}
        for loc in data[park]:
            vals = data[park][loc]
            total = 0
            for v in vals:
                total += v
            avg = total / len(vals)
            result[park][loc] = format(avg, ".2f")

    return result


def build_park_summary(reviews):
    summary = {}

    for r in reviews:
        park = r["park"]
        loc = r["location"]
        rating_text = r["rating"]

        if park not in summary:
            summary[park] = {
                "number_of_reviews": 0,
                "number_of_positive_reviews": 0,
                "rating_total": 0,
                "rating_count": 0,
                "countries": [],
            }

        summary[park]["number_of_reviews"] += 1


        if rating_text.isdigit():
            rating = int(rating_text)
            summary[park]["rating_total"] += rating
            summary[park]["rating_count"] += 1


            if rating >= 4:
                summary[park]["number_of_positive_reviews"] += 1


        if loc not in summary[park]["countries"]:
            summary[park]["countries"].append(loc)


    for park in summary:
        count = summary[park]["rating_count"]
        if count == 0:
            summary[park]["average_rating"] = "0.00"
        else:
            avg = summary[park]["rating_total"] / count
            summary[park]["average_rating"] = format(avg, ".2f")

        summary[park]["number_of_countries"] = len(summary[park]["countries"])


        del summary[park]["rating_total"]
        del summary[park]["rating_count"]

    return summary