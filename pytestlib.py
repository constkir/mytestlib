import sys
def find_all_tests():
    main_module = sys.modules.get('__main__')
    tests = []
    samples = getattr(main_module,'samples',None)
    if samples != None:
        tests += samples
    else:
        for i in range(100):
            sname = 'sample'+str(i)
            sample = getattr(main_module,sname,None)
            if sample != None:
                tests.append(sample)
    if len(tests) == 0:
        raise NameError('Samples not found')
    for i in range(100):
        tname = 'tests'+str(i)
        t = getattr(main_module,tname,None)
        if t != None:
            tests += t
    return tests
            
test_name = ''
answer_name = ''
test_ext = ''
answer_ext = 'a'
number_len = 2


def write_all_tests(tests):
    main_module = sys.modules.get('__main__')
    fmt = getattr(main_module,'fmt',None)
    if fmt == None:
        raise NameError('Метод fmt не определен')
    solve = getattr(main_module,'solve',None)
    if solve == None:
        raise NameError('Метод solve не определен')
    nlen = max(number_len,len(str(len(tests))))
    for n, t in enumerate(tests,1):
        tname = test_name+str(n).zfill(nlen)+'.'+test_ext
        with open(tname,'w') as f:
            f.write(fmt(t))
        tname = answer_name+str(n).zfill(nlen)+'.'+answer_ext
        with open(tname,'w') as f:
            f.write(solve(t))

def do():
    tests = find_all_tests()
    write_all_tests(tests)
