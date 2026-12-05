"""Tabulación descriptiva de GA-PE-02 (Python 3; biblioteca estándar)."""
import csv
import re
from collections import Counter
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'datos'
ROLES = {'cajeros': ('CJ', 2), 'administrador': ('AD', 1), 'clientes': ('CL', 4)}
COMMON = (1, 2, 8)


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        return reader.fieldnames, list(reader)


def write_csv(path, rows):
    with path.open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def percent(n, d):
    return f'{100*n/d:.2f}' if d else ''


def summarize(role, question, text, values, total, common_id=''):
    c = Counter(values)
    n = len(values)
    highest = max(c.values(), default=0)
    modes = sorted(k for k, v in c.items() if v == highest)
    mode = ';'.join(map(str, modes)) if highest > 1 or n == 1 else ('Sin moda' if n else '')
    return dict(rol=role, pregunta=question, enunciado=text, comparable=common_id,
                n_total=total, n_validas=n, n_omitidas=total-n,
                **{f'f{i}': c[i] for i in range(1,6)},
                **{f'pct{i}': percent(c[i],n) for i in range(1,6)},
                media=f'{mean(values):.2f}' if n else '', moda=mode)


def tex(s):
    mapping = {'&':r'\&','%':r'\%','_':r'\_','#':r'\#','$':r'\$',
               '{':r'\{','}':r'\}','\\':r'\textbackslash{}'}
    return ''.join(mapping.get(c,c) for c in str(s))


def main():
    result, common, texts, valid_open = [], {}, {}, set()
    for role, (prefix, total) in ROLES.items():
        keys, rows = read_csv(DATA / f'cuestionario_{role}.csv')
        expected = [f'Q-{prefix}{i:02}' for i in range(1,13)]
        if keys != ['codigo'] + expected:
            raise ValueError(f'Encabezados incorrectos: {role}')
        if len(rows) != total or {r['codigo'] for r in rows} != {f'{prefix}{i:02}' for i in range(1,total+1)}:
            raise ValueError(f'Códigos o cantidad incorrectos: {role}')
        if any(None in row or None in row.values() for row in rows):
            raise ValueError(f'Fila incompleta: {role}')
        source = (ROOT/'instrumentos'/f'cuestionario_{role}.tex').read_text(encoding='utf-8')
        questions = re.findall(r'^\\item \\textbf\{(Q-[A-Z]{2}\d{2})\} \((Likert|Abierta)\): (.+)$', source, re.M)
        if [q[0] for q in questions] != expected or [q[1] for q in questions] != ['Likert']*8+['Abierta']*4:
            raise ValueError(f'Instrumento no coincide: {role}')
        for i,(q, _, statement) in enumerate(questions[:8],1):
            vals=[]
            for r in rows:
                v=r[q].strip()
                if v:
                    if v not in ('1','2','3','4','5'):
                        raise ValueError(f'Likert inválida: {q}')
                    vals.append(int(v))
            cid=f'COM-{i:02}' if i in COMMON else ''
            result.append(summarize(role,q,statement,vals,total,cid))
            if i in COMMON:
                if i in texts and texts[i]!=statement:
                    raise ValueError(f'Enunciados comunes distintos: {i}')
                texts[i]=statement
                common.setdefault(i,[]).extend(vals)
        for row in rows:
            for q in expected[8:]:
                if row[q].strip(): valid_open.add((role,row['codigo'],q))
    for i in COMMON:
        q=f'COM-{i:02}'
        result.append(summarize('conjunto descriptivo',q,texts[i],common[i],sum(v[1] for v in ROLES.values()),q))
    write_csv(DATA/'cuestionario_resumen.csv',result)
    _, coded=read_csv(DATA/'codificacion_abiertas.csv')
    seen=set(); counts=Counter(); totals=Counter()
    for r in coded:
        key=(r['rol'],r['codigo'],r['pregunta'])
        if key not in valid_open or key in seen:
            raise ValueError(f'Codificación no válida: {key}')
        seen.add(key); group=(r['rol'],r['pregunta']); totals[group]+=1
        cats={x.strip() for x in r['categorias'].split(';') if x.strip()}
        if not cats: raise ValueError(f'Sin categoría: {key}')
        if not r['estado'].strip(): raise ValueError(f'Sin estado de validación: {key}')
        for cat in cats: counts[group+(cat,)]+=1
    if seen!=valid_open: raise ValueError('Faltan respuestas abiertas por codificar')
    status = 'Validada' if all(r['estado']=='Validada' for r in coded) else 'Provisional; pendiente de revisión'
    themes=[dict(rol=r,pregunta=q,categoria=c,frecuencia=n,n_respuestas=totals[r,q],porcentaje=percent(n,totals[r,q]),estado=status) for (r,q,c),n in sorted(counts.items())]
    write_csv(DATA/'cuestionario_abiertas_resumen.csv',themes)
    lines=[r'\begin{longtable}{@{}llrrrrrrrl@{}}',r'\caption{Frecuencias, media y moda de las valoraciones Likert}\label{tab:cuestionario-likert}\\',r'\toprule Rol & Ítem & $n$ & 1 & 2 & 3 & 4 & 5 & Media & Moda \\',r'\midrule\endfirsthead',r'\toprule Rol & Ítem & $n$ & 1 & 2 & 3 & 4 & 5 & Media & Moda \\',r'\midrule\endhead',r'\bottomrule\endfoot']
    names={'cajeros':'Caj.','administrador':'Adm.','clientes':'Cli.','conjunto descriptivo':'Total'}
    for r in result:
        vals=[names[r['rol']],r['pregunta'],r['n_validas']]+[r[f'f{i}'] for i in range(1,6)]+[r['media'].replace('.',','),r['moda']]
        lines.append(' & '.join(tex(v) for v in vals)+r' \\')
    lines.append(r'\end{longtable}')
    (ROOT/'tablas').mkdir(exist_ok=True)
    (ROOT/'tablas'/'tabla_cuestionario.tex').write_text('\n'.join(lines)+'\n',encoding='utf-8',newline='\n')
    print(f'{len(result)} distribuciones Likert (24 por rol y 3 conjuntas); {len(seen)} abiertas; codificación: {status}.')

if __name__=='__main__': main()
