import json
import csv


class ExporterBase:
    def export(self, data, filename):

        return ""


class TxtExporter(ExporterBase):
    def export(self, data, filename):
        path = filename + ".txt"
        with open(path, "w", encoding="utf-8") as f:
            for park in data:
                f.write(park + "\n")
                f.write("  number_of_reviews: " + str(data[park]["number_of_reviews"]) + "\n")
                f.write("  number_of_positive_reviews: " + str(data[park]["number_of_positive_reviews"]) + "\n")
                f.write("  average_rating: " + str(data[park]["average_rating"]) + "\n")
                f.write("  number_of_countries: " + str(data[park]["number_of_countries"]) + "\n")
                f.write("\n")
        return path


class CsvExporter(ExporterBase):
    def export(self, data, filename):
        path = filename + ".csv"
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["park", "number_of_reviews", "number_of_positive_reviews", "average_rating", "number_of_countries"])

            for park in data:
                row = [
                    park,
                    data[park]["number_of_reviews"],
                    data[park]["number_of_positive_reviews"],
                    data[park]["average_rating"],
                    data[park]["number_of_countries"],
                ]
                writer.writerow(row)
        return path


class JsonExporter(ExporterBase):
    def export(self, data, filename):
        path = filename + ".json"
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        return path


def create_exporter(fmt):
    fmt = fmt.strip().upper()

    if fmt == "TXT":
        return TxtExporter()
    if fmt == "CSV":
        return CsvExporter()
    if fmt == "JSON":
        return JsonExporter()


    return TxtExporter()