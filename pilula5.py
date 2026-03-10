import locale
locale.setlocale(locale.LC_ALL,'pt_BR.UTF-8')
r1 = float(input('Receita1:'))
r2 = float(input('Receita2:'))
r3 = float(input('Receita3:'))
total = r1 + r2 + r3
print(f'Mês 1 {locale.currency(r1,grouping=True)}')
print(f'Mês 2 {locale.currency(r1,grouping=True)}')
print(f'Mês 3 {locale.currency(r1,grouping=True)}')
print(f'Total {locale.currency(total,grouping=True)}')
