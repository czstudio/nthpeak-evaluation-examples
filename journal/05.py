from datetime import datetime
cut = datetime.fromisoformat('2027-01-01T00:00:00+00:00')
for stamp in ['2027-01-01T00:30:00+01:00',
              '2027-01-01T00:00:00+00:00',
              '2026-12-31T20:00:00-05:00', None]:
    t = datetime.fromisoformat(stamp) if stamp else None
    print(stamp, 'ask' if t is None else
          'include' if t < cut else 'hold')
