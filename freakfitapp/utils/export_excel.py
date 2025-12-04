import datetime
import json
from openpyxl import Workbook
from django.http import HttpResponse


def export_as_excel(modeladmin, request, queryset):
    wb = Workbook()
    ws = wb.active
    ws.title = "Data"

    # Get all model fields dynamically
    fields = [field.name for field in modeladmin.model._meta.fields]
    ws.append(fields)

    for obj in queryset:
        row = []
        for field in fields:
            value = getattr(obj, field)

            # JSON / dict formatting
            if isinstance(value, (dict, list)):
                value = json.dumps(value, indent=2)

            # datetime formatting
            if hasattr(value, "strftime"):
                value = value.strftime("%Y-%m-%d %H:%M")

            row.append(value)
        ws.append(row)

    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    filename = f"{modeladmin.model.__name__}_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    response["Content-Disposition"] = f"attachment; filename={filename}"

    wb.save(response)
    return response


export_as_excel.short_description = "📥 Download selected rows as Excel"
