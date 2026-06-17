def rashala(a, b, c, d, f):                 #1ВАРИАНТ
    try:
        print(f'/\/\/\Вот ваш пример : ({a}+{b}/{c}-{d}) + {f}**0.5')       #ывводим уравнение
        a = float(a)                    #предвидим ошибку записи чисел в виде str
        b = float(b)
        c = float(c)
        d = float(d)
        f = float(f)
        y = (a + b)/(c - d) + f**0.5        #вычисляем уравнение
        print(f' ------(раздел для нагядности)-------Вот решение вашего примерчика :{y}')
        return y
    except ValueError:      
        print(f'Вы задали не тот тип данных')
    except ZeroDivisionError:
        print(f'На ноль делить нельзя')

