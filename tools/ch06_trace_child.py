"""Child of tools/ch06_flow.py (19 Dec 2026): runs ONE program of Chapter 6 in Python 3.12 and reports, as JSON on
stdout, what each line did: the names it tied (with the value's repr and type), what it printed, and where Python
stopped with an error (the message exactly as Python prints its last line). Reads the program from stdin.
Never run by hand; the parent calls  py -3.12 -X utf8 -I tools/ch06_trace_child.py < program."""
import builtins
import io
import json
import sys
import traceback

src = sys.stdin.read()
res = {'events': [], 'error': None, 'error_line': None, 'syntax': False, 'output': ''}
try:
    code = compile(src, 'program.py', 'exec')
except SyntaxError as e:
    res['syntax'] = True
    res['error_line'] = e.lineno
    res['error'] = traceback.format_exception_only(type(e), e)[-1].strip()
    print(json.dumps(res))
    sys.exit(0)

env = {'__name__': '__main__', '__builtins__': builtins}
out = io.StringIO()
real_print = builtins.print
cur = {'line': None}
events = res['events']


def snap():
    return {k: (repr(v), type(v).__name__) for k, v in env.items()
            if not k.startswith('__') and type(v).__name__ != 'module'}


before = {'s': {}}


def tracer(frame, event, arg):
    if frame.f_code.co_filename != 'program.py':
        return None
    if event == 'line':
        flush()
        cur['line'] = frame.f_lineno
        before['s'] = snap()
    return tracer


def flush():
    if cur['line'] is None:
        return
    now = snap()
    changed = {k: v for k, v in now.items() if before['s'].get(k) != v}
    events.append({'line': cur['line'], 'tied': changed, 'printed': ''})


def my_print(*a, **k):
    buf = io.StringIO()
    k2 = dict(k)
    k2['file'] = buf
    real_print(*a, **k2)
    out.write(buf.getvalue())
    pending.append([cur['line'], buf.getvalue()])


pending = []
builtins.print = my_print
sys.settrace(tracer)
try:
    exec(code, env)
    sys.settrace(None)
    flush()
except BaseException as e:
    sys.settrace(None)
    tb = traceback.extract_tb(e.__traceback__)
    lines = [f.lineno for f in tb if f.filename == 'program.py']
    res['error_line'] = lines[-1] if lines else cur['line']
    res['error'] = traceback.format_exception_only(type(e), e)[-1].strip()
finally:
    builtins.print = real_print
# pieces: [line, text] for every print() call, in order (the line that was running when it printed)
res['output'] = out.getvalue()
res['pieces'] = pending
print(json.dumps(res))
