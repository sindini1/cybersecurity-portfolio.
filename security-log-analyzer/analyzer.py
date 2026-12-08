"""Analyze normalized synthetic authentication CSV logs; no network access."""
import argparse
import csv
import ipaddress
import json
from collections import defaultdict, deque
from datetime import datetime, timedelta, timezone
from pathlib import Path

FIELDS = {'timestamp','username','source_ip','result'}

def load(path):
    events, errors = [], []
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        if not FIELDS.issubset(reader.fieldnames or []):
            raise ValueError('Missing required CSV fields')
        for line, row in enumerate(reader, 2):
            try:
                ts = datetime.fromisoformat(row['timestamp'].replace('Z','+00:00'))
                if ts.tzinfo is None: raise ValueError('timestamp requires timezone')
                user = row['username'].strip().lower()
                ip = str(ipaddress.ip_address(row['source_ip']))
                result = row['result'].strip().lower()
                if not user or result not in ('success','failure'): raise ValueError('invalid user/result')
                events.append((ts.astimezone(timezone.utc),user,ip,result))
            except (ValueError, TypeError, AttributeError, KeyError) as e:
                errors.append({'line':line,'error':str(e)})
    return sorted(events), errors

def analyze(events, threshold=5, minutes=10):
    if threshold < 2 or minutes < 1: raise ValueError('threshold >= 2 and minutes >= 1 required')
    window = timedelta(minutes=minutes)
    failures, spray = defaultdict(deque), defaultdict(deque)
    alerts = []
    def emit(rule, ts, ip, user, count, severity):
        alerts.append(dict(rule=rule,timestamp=ts.isoformat(),source_ip=ip,username=user,count=count,severity=severity))
    for ts,user,ip,result in sorted(events):
        q, s = failures[(user,ip)], spray[ip]
        while q and ts-q[0] > window: q.popleft()
        while s and ts-s[0][0] > window: s.popleft()
        if result == 'failure':
            old_users = {u for _,u in s}
            q.append(ts); s.append((ts,user))
            if len(q) == threshold: emit('repeated_failures',ts,ip,user,len(q),'medium')
            distinct = {u for _,u in s}
            if len(old_users) < threshold <= len(distinct): emit('possible_password_spray',ts,ip,None,len(distinct),'medium')
        elif len(q) >= threshold:
            emit('success_after_failures',ts,ip,user,len(q),'high')
            q.clear()
    return alerts

def report(path, threshold=5, minutes=10):
    events, errors = load(path)
    alerts = analyze(events, threshold, minutes)
    return {'events_processed':len(events),'invalid_rows':errors,'threshold':threshold,'window_minutes':minutes,
            'alert_count':len(alerts),'alerts':alerts}

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('input'); p.add_argument('--output',default='report.json'); p.add_argument('--threshold',type=int,default=5); p.add_argument('--minutes',type=int,default=10)
    args = p.parse_args()
    try: result = report(args.input,args.threshold,args.minutes)
    except (OSError,ValueError) as e: p.error(str(e))
    Path(args.output).write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(f"Processed {result['events_processed']} events; {result['alert_count']} alerts; {len(result['invalid_rows'])} invalid rows")
