import matplotlib
matplotlib.use('Agg')   # 🔥 IMPORTANT FIX

import matplotlib.pyplot as plt
import os
from django.conf import settings
import pandas as pd

def generate_charts(queryset):
    data = list(queryset.values())
    df = pd.DataFrame(data)

    if df.empty:
        return None

    chart_path = os.path.join(settings.MEDIA_ROOT, 'chart.png')

    counts = df['sound_type'].value_counts()

    plt.figure()
    counts.plot(kind='bar')

    plt.title("Sound Type Distribution")
    plt.xlabel("Sound Type")
    plt.ylabel("Count")

    plt.tight_layout()
    plt.savefig(chart_path)
    plt.close()

    return 'media/chart.png'