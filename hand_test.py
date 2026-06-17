from main import rashala

tests = [(1, 1, 1, 1, 1), (0.1, 2, 12, '1', 0.1),(-1, -1, 'привет', -1, 2),(-1, -1, 1, -1, -2), (-1, -1, -1, 1, 2), (1, 1, 0, 0, 1)]
def testiki(tes):
    for i in tes:
        rashala(*i)


if __name__ == '__main__':
    testiki(tests)

