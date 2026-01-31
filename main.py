"""
This module is responsible for the overall program flow. It controls how the user interacts with the
program and how the program behaves. It uses the other modules to interact with the user, carry out
processing, and for visualising information.

Note:   any user input/output should be done in the module 'tui'
        any processing should be done in the module 'process'
        any visualisation should be done in the module 'visual'
"""


from tui import (
    print_title,
    print_data_loaded,
    display_menu,
    display_view_data_menu,
    display_visualise_data_menu,
    display_export_menu,
    ask_park_name,
    ask_reviewer_location,
    ask_year,
    ask_export_format,
    ask_export_filename,
)

from process import (
    load_reviews,
    get_reviews_by_park,
    count_reviews_by_park_and_location,
    average_score_by_park_and_year,
    average_score_per_park_by_location,
    count_reviews_per_park,
    top_10_locations_by_avg_rating_for_park,
    avg_rating_by_month_for_park,
    build_park_summary,
)

from visual import (
    plot_reviews_per_park_pie,
    plot_top_10_locations_bar,
    plot_avg_rating_by_month_bar,
)

from exporter import create_exporter


def main():
    print_title()

    file_path = "data/disneyland_reviews.csv"
    reviews = load_reviews(file_path)
    print_data_loaded(len(reviews))

    while True:
        choice = display_menu()


        if choice == "A":
            sub = display_view_data_menu()


            if sub == "A":
                park = ask_park_name()
                park_reviews = get_reviews_by_park(reviews, park)

                if len(park_reviews) == 0:
                    print("No reviews found for this park.\n")
                else:
                    print(f"\nShowing {len(park_reviews)} reviews for {park}:\n")
                    for r in park_reviews:
                        print(f"- Rating: {r['rating']} | Date: {r['year_month']} | Location: {r['location']}")
                    print()


            elif sub == "B":
                park = ask_park_name()
                location = ask_reviewer_location()
                count = count_reviews_by_park_and_location(reviews, park, location)
                print(f"\nNumber of reviews: {count}\n")


            elif sub == "C":
                park = ask_park_name()
                year = ask_year()
                avg = average_score_by_park_and_year(reviews, park, year)

                if avg is None:
                    print("\nNo data found.\n")
                else:
                    print(f"\nAverage rating for {park} in {year}: {avg}\n")


            elif sub == "D":
                result = average_score_per_park_by_location(reviews)


                print("\nAverage rating per park by reviewer location:\n")
                for park_name in result:
                    print(f"{park_name}:")
                    locations = result[park_name]
                    for loc in locations:
                        print(f"  - {loc}: {locations[loc]}")
                    print()

            else:
                print("\nInvalid option.\n")


        elif choice == "B":
            sub = display_visualise_data_menu()


            if sub == "A":
                counts = count_reviews_per_park(reviews)
                plot_reviews_per_park_pie(counts)


            elif sub == "B":
                park = ask_park_name()
                data = top_10_locations_by_avg_rating_for_park(reviews, park)

                if len(data) == 0:
                    print("\nNo data found.\n")
                else:
                    plot_top_10_locations_bar(data, park)

            elif sub == "C":
                park = ask_park_name()
                data = avg_rating_by_month_for_park(reviews, park)

                if len(data) == 0:
                    print("\nNo data found.\n")
                else:
                    plot_avg_rating_by_month_bar(data, park)

            else:
                print("\nInvalid option.\n")

        elif choice == "C":
            display_export_menu()
            fmt = ask_export_format()
            filename = ask_export_filename()

            summary = build_park_summary(reviews)
            exporter = create_exporter(fmt)

            out_path = exporter.export(summary, filename)
            print(f"\nExport done: {out_path}\n")

        elif choice == "X":
            print("\nExit the program.\n")
            break

        else:
            print("\nInvalid option. Please try again.\n")


if __name__ == "__main__":
    main()


