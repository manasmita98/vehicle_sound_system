


from django.shortcuts import render
from sounds.models import SoundRecord
from .charts import generate_charts



import pandas as pd

def dashboard(request):
    records = SoundRecord.objects.all()
    data = list(records.values())
    df = pd.DataFrame(data)

    total = len(df)

    if not df.empty:
        most_common = df['sound_type'].mode()[0]
    else:
        most_common = "N/A"

    chart = generate_charts(records)

    return render(request, 'dashboard.html', {
        'chart': chart,
        'total': total,
        'most_common': most_common
    })