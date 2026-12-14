"""检查讲义、练习和答案的 CSV 关联记录，不判断正文正误。"""
import argparse
import csv
from pathlib import Path


def read_table(root, name, fields, errors):
    key = fields[0]
    records = {}
    with (root / name).open(encoding='utf-8-sig', newline='') as stream:
        rows = csv.DictReader(stream, strict=True)
        if not rows.fieldnames or not set(fields).issubset(rows.fieldnames) or len(set(rows.fieldnames)) != len(rows.fieldnames):
            raise ValueError(f'{name} 表头应包含 {fields}，列名不能重复')
        for row in rows:
            loc = f'{name}:{rows.line_num}'
            if None in row:
                errors.append(f'{loc} 多余字段，请检查逗号')
            data = {k: (row[k] or '').strip() for k in fields}
            for k, value in data.items():
                if not value:
                    errors.append(f'{loc} 缺少{k}')
            ident = data[key]
            if not ident:
                continue
            if ident in records:
                errors.append(f'{loc} 重复{key} {ident}')
            else:
                records[ident] = data
    if not records:
        errors.append(f'{name} 没有有效记录')
    return records


def check(root):
    errors = []
    topics = read_table(root, 'topics.csv', ['考点', '优先级', '来源', '讲义位置'], errors)
    questions = read_table(root, 'questions.csv', ['题号', '考点', '类型', '来源'], errors)
    answers = read_table(root, 'answers.csv', ['题号', '状态'], errors)
    covered = set()
    for qid, row in questions.items():
        if row['类型'] not in ('原题', '改编', '自编'):
            errors.append(f'{qid} 类型应为原题、改编或自编')
        for part in row['考点'].split(';'):
            topic = part.strip()
            if topic not in topics:
                errors.append(f'{qid} 未知考点 {topic}')
            else:
                covered.add(topic)
        if qid not in answers:
            errors.append(f'{qid} 缺答案')
    for topic, row in topics.items():
        if row['优先级'] not in ('高', '中', '低', '待定'):
            errors.append(f'{topic} 优先级无效')
        if row['优先级'] == '高' and topic not in covered:
            errors.append(f'{topic} 重点未配练习')
    for qid, row in answers.items():
        if qid not in questions:
            errors.append(f'{qid} 答案没有对应题目')
        if row['状态'] != '已核':
            errors.append(f'{qid} 答案未核实：{row["状态"]}')
    return errors


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path, help='包含三份 CSV 的目录')
    try:
        issues = check(parser.parse_args().root)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    for issue in issues:
        print(issue)
    if not issues:
        print('关联记录检查通过。未验证正文、来源真实性或答案正误。')
    raise SystemExit(int(bool(issues)))
