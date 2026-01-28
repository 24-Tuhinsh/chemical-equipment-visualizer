from django.shortcuts import render
from django.http import JsonResponse
import csv
import io
from .models import EquipmentDataset

# Dynamic CSV upload handler
def upload_csv(request):
    if request.method == "POST" and request.FILES.get("file"):
        csv_file = request.FILES["file"]

        # Ensure file is CSV
        if not csv_file.name.endswith('.csv'):
            return JsonResponse({"error": "File is not CSV type"}, status=400)

        # Read CSV
        data_set = csv_file.read().decode('UTF-8')
        io_string = io.StringIO(data_set)
        reader = csv.DictReader(io_string, delimiter=',')  # assumes comma-separated

        created_count = 0
        skipped_rows = []

        for row in reader:
            try:
                # Create object dynamically based on available fields
                data = {}
                if "name" in row:
                    data["name"] = row["name"].strip()
                if "pressure" in row:
                    data["pressure"] = float(row["pressure"])
                if "temperature" in row:
                    data["temperature"] = float(row["temperature"])

                # Only create if at least name is present
                if "name" not in data:
                    raise ValueError("Missing required field: name")

                EquipmentDataset.objects.create(**data)
                created_count += 1

            except Exception as e:
                skipped_rows.append({"row": row, "error": str(e)})
                continue

        return JsonResponse({
            "message": f"{created_count} records uploaded successfully.",
            "skipped_rows": skipped_rows
        })

    return JsonResponse({"error": "POST request with CSV file required."}, status=400)


# HTML form to upload CSV
def upload_form(request):
    return render(request, "upload.html")
