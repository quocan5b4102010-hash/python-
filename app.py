from flask import Flask, render_template_string
import json

app = Flask(__name__)

# Dữ liệu mind_map_data giữ nguyên
mind_map_data = {
    "id": "root",
    "name": "Lộ trình học Python",
    "color": "#0000FF",
    "children": [
        {
            "id": "basics",
            "name": "Cơ bản (Basics)",
            "color": "#00FF00",
            "children": [
                {"id": "install", "name": "Cài đặt và Môi trường", "children": []},
                {"id": "variables", "name": "Biến và Kiểu dữ liệu", "children": []},
                {"id": "operators", "name": "Toán tử", "children": []},
                {"id": "control", "name": "Cấu trúc điều khiển", "children": []},
                {"id": "functions", "name": "Hàm cơ bản", "children": []},
                {"id": "data_structures", "name": "Cấu trúc dữ liệu cơ bản", "children": []},
                {
                    "id": "basic_funcs",
                    "name": "Hàm liên quan",
                    "children": [
                        {"id": "abs", "name": "abs"},
                        {"id": "all", "name": "all"},
                        {"id": "any", "name": "any"},
                        {"id": "bin", "name": "bin"},
                        {"id": "bool", "name": "bool"},
                        {"id": "chr", "name": "chr"},
                        {"id": "float", "name": "float"},
                        {"id": "int", "name": "int"},
                        {"id": "len", "name": "len"},
                        {"id": "max", "name": "max"},
                        {"id": "min", "name": "min"},
                        {"id": "ord", "name": "ord"},
                        {"id": "pow", "name": "pow"},
                        {"id": "print", "name": "print"},
                        {"id": "range", "name": "range"},
                        {"id": "round", "name": "round"},
                        {"id": "str", "name": "str"},
                        {"id": "sum", "name": "sum"},
                        {"id": "type", "name": "type"}
                    ]
                }
            ]
        },
        {
            "id": "intermediate",
            "name": "Trung cấp (Intermediate)",
            "color": "#FFFF00",
            "children": [
                {"id": "oop", "name": "Lập trình hướng đối tượng", "children": []},
                {"id": "exceptions", "name": "Xử lý ngoại lệ", "children": []},
                {"id": "file_io", "name": "Đọc/ghi file", "children": []},
                {"id": "modules", "name": "Modules và Packages", "children": []},
                {"id": "lambda", "name": "Lambda và Comprehensions", "children": []},
                {"id": "strings_regex", "name": "Xử lý chuỗi và Regex", "children": []},
                {
                    "id": "inter_funcs",
                    "name": "Hàm liên quan",
                    "children": [
                        {"id": "ascii", "name": "ascii"},
                        {"id": "callable", "name": "callable"},
                        {"id": "compile", "name": "compile"},
                        {"id": "delattr", "name": "delattr"},
                        {"id": "dir", "name": "dir"},
                        {"id": "enumerate", "name": "enumerate"},
                        {"id": "eval", "name": "eval"},
                        {"id": "exec", "name": "exec"},
                        {"id": "filter", "name": "filter"},
                        {"id": "format", "name": "format"},
                        {"id": "getattr", "name": "getattr"},
                        {"id": "globals", "name": "globals"},
                        {"id": "hasattr", "name": "hasattr"},
                        {"id": "hash", "name": "hash"},
                        {"id": "help", "name": "help"},
                        {"id": "hex", "name": "hex"},
                        {"id": "id", "name": "id"},
                        {"id": "input", "name": "input"},
                        {"id": "isinstance", "name": "isinstance"},
                        {"id": "issubclass", "name": "issubclass"},
                        {"id": "iter", "name": "iter"},
                        {"id": "locals", "name": "locals"},
                        {"id": "map", "name": "map"},
                        {"id": "memoryview", "name": "memoryview"},
                        {"id": "next", "name": "next"},
                        {"id": "object", "name": "object"},
                        {"id": "oct", "name": "oct"},
                        {"id": "open", "name": "open"},
                        {"id": "repr", "name": "repr"},
                        {"id": "reversed", "name": "reversed"},
                        {"id": "setattr", "name": "setattr"},
                        {"id": "slice", "name": "slice"},
                        {"id": "sorted", "name": "sorted"},
                        {"id": "vars", "name": "vars"},
                        {"id": "zip", "name": "zip"}
                    ]
                }
            ]
        },
        {
            "id": "advanced",
            "name": "Nâng cao (Advanced)",
            "color": "#FFA500",
            "children": [
                {"id": "decorators", "name": "Decorators và Generators", "children": []},
                {"id": "multithreading", "name": "Multithreading và Multiprocessing", "children": []},
                {"id": "async", "name": "Lập trình bất đồng bộ", "children": []},
                {"id": "metaclasses", "name": "Metaclasses và Advanced OOP", "children": []},
                {"id": "libraries", "name": "Libraries phổ biến", "children": []},
                {"id": "testing", "name": "Testing và Debugging", "children": []},
                {"id": "deployment", "name": "Deployment và Best Practices", "children": []},
                {
                    "id": "adv_funcs",
                    "name": "Hàm liên quan",
                    "children": [
                        {"id": "aiter", "name": "aiter"},
                        {"id": "anext", "name": "anext"},
                        {"id": "breakpoint", "name": "breakpoint"},
                        {"id": "bytearray", "name": "bytearray"},
                        {"id": "bytes", "name": "bytes"},
                        {"id": "classmethod", "name": "classmethod"},
                        {"id": "complex", "name": "complex"},
                        {"id": "copyright", "name": "copyright"},
                        {"id": "credits", "name": "credits"},
                        {"id": "divmod", "name": "divmod"},
                        {"id": "exit", "name": "exit"},
                        {"id": "frozenset", "name": "frozenset"},
                        {"id": "license", "name": "license"},
                        {"id": "list", "name": "list"},
                        {"id": "property", "name": "property"},
                        {"id": "quit", "name": "quit"},
                        {"id": "set", "name": "set"},
                        {"id": "staticmethod", "name": "staticmethod"},
                        {"id": "super", "name": "super"},
                        {"id": "tuple", "name": "tuple"}
                    ]
                }
            ]
        }
    ]
}

# Dữ liệu glossary được cập nhật với tất cả các hàm
glossary = {
    "abs": {
        "meaning": "Hàm abs() dùng để lấy giá trị tuyệt đối của một số, nghĩa là biến số âm thành dương, còn số dương giữ nguyên. Ví dụ, nếu bạn có số -10, abs sẽ trả về 10. Điều này rất hữu ích khi bạn muốn tính khoảng cách hoặc giá trị không âm trong toán học hoặc lập trình.",
        "usage": "abs(x) - Trong đó x có thể là số nguyên (int), số thực (float), hoặc số phức (complex, chỉ lấy modulus).",
        "example": "print(abs(-5))  # Kết quả: 5\nprint(abs(3.14))  # Kết quả: 3.14\nprint(abs(-3 + 4j))  # Kết quả: 5.0 (khoảng cách từ gốc tọa độ)"
    },
    "all": {
        "meaning": "Hàm all() kiểm tra xem tất cả các phần tử trong một danh sách (hoặc iterable khác) có đều là True không. Nếu tất cả đều đúng (True), nó trả về True; chỉ cần một cái False là trả về False. Giống như kiểm tra 'tất cả học sinh đều đạt điểm cao' – nếu một em không đạt, thì False.",
        "usage": "all(iterable) - iterable là list, tuple, set, v.v., chứa các giá trị có thể đánh giá là True/False (như số !=0 là True, 0 là False; chuỗi rỗng là False).",
        "example": "print(all([True, True, True]))  # Kết quả: True\nprint(all([1, 2, 0]))  # Kết quả: False (vì 0 là False)\nprint(all([]))  # Kết quả: True (danh sách rỗng coi như tất cả True)"
    },
    "any": {
        "meaning": "Hàm any() kiểm tra xem có ít nhất một phần tử nào trong iterable là True không. Nếu có dù chỉ một, trả True; nếu tất cả False, trả False. Giống như 'có ai trong lớp đạt điểm cao không?' – chỉ cần một em là True.",
        "usage": "any(iterable) - Tương tự all(), iterable chứa giá trị True/False.",
        "example": "print(any([False, False, True]))  # Kết quả: True\nprint(any([0, '', None]))  # Kết quả: False\nprint(any([]))  # Kết quả: False"
    },
    "bin": {
        "meaning": "Hàm bin() chuyển đổi một số nguyên thành chuỗi biểu diễn nhị phân (binary), bắt đầu bằng '0b'. Ví dụ, 10 thành '0b1010'. Nhị phân là hệ cơ số 2, chỉ dùng 0 và 1, hữu ích trong lập trình low-level.",
        "usage": "bin(integer) - integer là số nguyên.",
        "example": "print(bin(10))  # Kết quả: '0b1010'\nprint(bin(-5))  # Kết quả: '-0b101'"
    },
    "bool": {
        "meaning": "Hàm bool() chuyển đổi bất kỳ giá trị nào thành True hoặc False. Quy tắc: 0, '', None, [] rỗng là False; còn lại là True. Dùng để check điều kiện trong if.",
        "usage": "bool(x) - x là bất kỳ giá trị nào.",
        "example": "print(bool(1))  # True\nprint(bool(0))  # False\nprint(bool('Hello'))  # True\nprint(bool(''))  # False"
    },
    "chr": {
        "meaning": "Hàm chr() chuyển đổi mã Unicode (số) thành ký tự tương ứng. Ví dụ, 65 là 'A'. Unicode là hệ thống mã hóa ký tự toàn cầu.",
        "usage": "chr(i) - i là số từ 0 đến 1114111.",
        "example": "print(chr(65))  # 'A'\nprint(chr(8364))  # '€'"
    },
    "float": {
        "meaning": "Hàm float() chuyển đổi thành số thực (float). Từ string, int, v.v. Hữu ích khi đọc input hoặc tính toán thập phân.",
        "usage": "float(x)",
        "example": "print(float('3.14'))  # 3.14\nprint(float(5))  # 5.0"
    },
    "int": {
        "meaning": "Hàm int() chuyển thành số nguyên (int). Từ string, float, v.v., có thể chỉ định base (cơ số). Hữu ích khi parse số từ text.",
        "usage": "int(x, base=10)",
        "example": "print(int('10'))  # 10\nprint(int('1010', 2))  # 10 (nhị phân)"
    },
    "len": {
        "meaning": "Hàm len() trả độ dài của container như list, string. Là số phần tử hoặc ký tự.",
        "usage": "len(object)",
        "example": "print(len('hello'))  # 5\nprint(len([1,2,3]))  # 3"
    },
    "max": {
        "meaning": "Hàm max() tìm giá trị lớn nhất trong iterable hoặc args. Có thể dùng key để so sánh custom.",
        "usage": "max(iterable, *[, key, default]) hoặc max(arg1, arg2, ...)",
        "example": "print(max([1,3,2]))  # 3\nprint(max('abc'))  # 'c'"
    },
    "min": {
        "meaning": "Hàm min() tìm giá trị nhỏ nhất, tương tự max.",
        "usage": "min(iterable, *[, key, default])",
        "example": "print(min([1,3,2]))  # 1"
    },
    "ord": {
        "meaning": "Hàm ord() chuyển ký tự thành mã Unicode. Ngược chr(), hữu ích mã hóa text.",
        "usage": "ord(c)",
        "example": "print(ord('A'))  # 65"
    },
    "pow": {
        "meaning": "Hàm pow() tính lũy thừa base^exp, có thể modulo mod. Tương đương ** nhưng có mod.",
        "usage": "pow(base, exp, mod=None)",
        "example": "print(pow(2, 3))  # 8\nprint(pow(2, 3, 5))  # 3 (8 % 5)"
    },
    "print": {
        "meaning": "Hàm print() in giá trị ra console. Cơ bản nhất để output.",
        "usage": "print(*objects, sep=' ', end='\\n', file=None, flush=False)",
        "example": "print('Hello', 'World')  # Hello World"
    },
    "range": {
        "meaning": "Hàm range() tạo sequence số nguyên, dùng trong for loop. Lazy, tiết kiệm memory.",
        "usage": "range(start, stop, step=1)",
        "example": "for i in range(5):\n    print(i)  # 0 1 2 3 4"
    },
    "round": {
        "meaning": "Hàm round() làm tròn số đến ndigits chữ số thập phân. Theo banker rounding.",
        "usage": "round(number, ndigits=None)",
        "example": "print(round(3.1416, 2))  # 3.14"
    },
    "str": {
        "meaning": "Hàm str() chuyển object thành string. Dùng để in hoặc nối chuỗi.",
        "usage": "str(object='')",
        "example": "print(str(123))  # '123'"
    },
    "sum": {
        "meaning": "Hàm sum() tính tổng iterable số, có start.",
        "usage": "sum(iterable, start=0)",
        "example": "print(sum([1,2,3]))  # 6"
    },
    "type": {
        "meaning": "Hàm type() trả type của object, hoặc tạo class động.",
        "usage": "type(object) hoặc type(name, bases, dict)",
        "example": "print(type(5))  # <class 'int'>"
    },
    "ascii": {
        "meaning": "Hàm ascii() chuyển đổi một đối tượng thành chuỗi biểu diễn ASCII, escape non-ASCII.",
        "usage": "ascii(object)",
        "example": "print(ascii('café'))  # 'caf\\xe9'"
    },
    "callable": {
        "meaning": "Hàm callable() kiểm tra xem một đối tượng có thể gọi như hàm không.",
        "usage": "callable(object)",
        "example": "print(callable(print))  # True"
    },
    "compile": {
        "meaning": "Hàm compile() biên dịch code string thành code object.",
        "usage": "compile(source, filename, mode)",
        "example": "code = compile('print(42)', '<string>', 'exec'); exec(code)  # In 42"
    },
    "delattr": {
        "meaning": "Hàm delattr() xóa attribute khỏi object.",
        "usage": "delattr(object, name)",
        "example": "delattr(obj, 'attr')  # Xóa obj.attr"
    },
    "dir": {
        "meaning": "Hàm dir() trả về list attributes của object.",
        "usage": "dir([object])",
        "example": "print(dir([]))  # List methods như 'append'"
    },
    "enumerate": {
        "meaning": "Hàm enumerate() thêm index vào iterable.",
        "usage": "enumerate(iterable, start=0)",
        "example": "for i, v in enumerate(['a', 'b']):\n    print(i, v)  # 0 a, 1 b"
    },
    "eval": {
        "meaning": "Hàm eval() đánh giá expression string.",
        "usage": "eval(expression, globals=None, locals=None)",
        "example": "print(eval('2 + 3'))  # 5"
    },
    "exec": {
        "meaning": "Hàm exec() thực thi statement string.",
        "usage": "exec(code, globals=None, locals=None)",
        "example": "exec('x = 5; print(x)')  # In 5"
    },
    "filter": {
        "meaning": "Hàm filter() lọc iterable dựa trên function.",
        "usage": "filter(function, iterable)",
        "example": "print(list(filter(lambda x: x % 2 == 0, [1,2,3,4])))  # [2,4]"
    },
    "format": {
        "meaning": "Hàm format() format giá trị theo spec.",
        "usage": "format(value, format_spec='')",
        "example": "print(format(1234567, ','))  # '1,234,567'"
    },
    "getattr": {
        "meaning": "Hàm getattr() lấy attribute từ object.",
        "usage": "getattr(object, name, default=None)",
        "example": "print(getattr(obj, 'attr'))  # Giá trị attr"
    },
    "globals": {
        "meaning": "Hàm globals() trả dict global variables.",
        "usage": "globals()",
        "example": "print(globals())  # Dict globals"
    },
    "hasattr": {
        "meaning": "Hàm hasattr() kiểm tra object có attribute không.",
        "usage": "hasattr(object, name)",
        "example": "print(hasattr(obj, 'attr'))  # True/False"
    },
    "hash": {
        "meaning": "Hàm hash() trả hash value của object.",
        "usage": "hash(object)",
        "example": "print(hash('hello'))  # Số hash"
    },
    "help": {
        "meaning": "Hàm help() mở help system.",
        "usage": "help([object])",
        "example": "help(print)  # In help cho print"
    },
    "hex": {
        "meaning": "Hàm hex() trả biểu diễn hex của integer.",
        "usage": "hex(number)",
        "example": "print(hex(255))  # '0xff'"
    },
    "id": {
        "meaning": "Hàm id() trả identity (memory address) của object.",
        "usage": "id(object)",
        "example": "print(id(var))  # Địa chỉ memory"
    },
    "input": {
        "meaning": "Hàm input() đọc input từ user.",
        "usage": "input([prompt])",
        "example": "name = input('Name: '); print(name)"
    },
    "isinstance": {
        "meaning": "Hàm isinstance() kiểm tra object là instance của class.",
        "usage": "isinstance(object, classinfo)",
        "example": "print(isinstance(5, int))  # True"
    },
    "issubclass": {
        "meaning": "Hàm issubclass() kiểm tra class là subclass.",
        "usage": "issubclass(class, classinfo)",
        "example": "print(issubclass(bool, int))  # True"
    },
    "iter": {
        "meaning": "Hàm iter() tạo iterator từ object.",
        "usage": "iter(object[, sentinel])",
        "example": "it = iter([1,2]); print(next(it))  # 1"
    },
    "locals": {
        "meaning": "Hàm locals() trả dict local variables.",
        "usage": "locals()",
        "example": "print(locals())  # Dict locals"
    },
    "map": {
        "meaning": "Hàm map() áp dụng function cho mỗi item.",
        "usage": "map(function, iterable, ...)",
        "example": "print(list(map(str, [1,2])))  # ['1', '2']"
    },
    "memoryview": {
        "meaning": "Hàm memoryview() tạo view vào memory.",
        "usage": "memoryview(object)",
        "example": "mv = memoryview(b'abc'); print(mv[0])  # 97"
    },
    "next": {
        "meaning": "Hàm next() lấy phần tử tiếp theo.",
        "usage": "next(iterator[, default])",
        "example": "print(next(iter([1,2])))  # 1"
    },
    "object": {
        "meaning": "Hàm object() tạo object base.",
        "usage": "object()",
        "example": "o = object(); print(type(o))  # <class 'object'>"
    },
    "oct": {
        "meaning": "Hàm oct() trả biểu diễn octal.",
        "usage": "oct(number)",
        "example": "print(oct(8))  # '0o10'"
    },
    "open": {
        "meaning": "Hàm open() mở file.",
        "usage": "open(file, mode='r', ...)",
        "example": "with open('file.txt', 'r') as f: print(f.read())"
    },
    "repr": {
        "meaning": "Hàm repr() trả string repr.",
        "usage": "repr(object)",
        "example": "print(repr([1,2]))  # '[1, 2]'"
    },
    "reversed": {
        "meaning": "Hàm reversed() trả iterator đảo ngược.",
        "usage": "reversed(sequence)",
        "example": "print(list(reversed([1,2,3])))  # [3,2,1]"
    },
    "setattr": {
        "meaning": "Hàm setattr() set attribute.",
        "usage": "setattr(object, name, value)",
        "example": "setattr(obj, 'x', 10)  # obj.x = 10"
    },
    "slice": {
        "meaning": "Hàm slice() tạo slice object.",
        "usage": "slice(start, stop[, step])",
        "example": "s = slice(1,3); print([1,2,3,4][s])  # [2,3]"
    },
    "sorted": {
        "meaning": "Hàm sorted() trả list sorted.",
        "usage": "sorted(iterable, key=None, reverse=False)",
        "example": "print(sorted([3,1,2]))  # [1,2,3]"
    },
    "vars": {
        "meaning": "Hàm vars() trả __dict__.",
        "usage": "vars([object])",
        "example": "print(vars())  # Dict attributes"
    },
    "zip": {
        "meaning": "Hàm zip() kết hợp iterables.",
        "usage": "zip(*iterables)",
        "example": "print(list(zip([1,2], ['a','b'])))  # [(1,'a'), (2,'b')]"
    },
    "aiter": {
        "meaning": "Hàm aiter() tạo async iterator.",
        "usage": "aiter(async_iterable)",
        "example": "async def gen(): yield 1; it = aiter(gen())"
    },
    "anext": {
        "meaning": "Hàm anext() lấy item tiếp theo từ async iterator.",
        "usage": "anext(aiterator, default=None)",
        "example": "await anext(it)  # Trong async context"
    },
    "breakpoint": {
        "meaning": "Hàm breakpoint() gọi debugger.",
        "usage": "breakpoint(*args, **kws)",
        "example": "breakpoint()  # Dừng để debug"
    },
    "bytearray": {
        "meaning": "Hàm bytearray() tạo mảng byte mutable.",
        "usage": "bytearray(source, encoding='utf-8')",
        "example": "ba = bytearray(b'hello'); ba[0] = 72; print(ba)  # b'Hello'"
    },
    "bytes": {
        "meaning": "Hàm bytes() tạo bytes immutable.",
        "usage": "bytes(source, encoding='utf-8')",
        "example": "print(bytes('hello', 'utf-8'))  # b'hello'"
    },
    "classmethod": {
        "meaning": "Hàm classmethod() tạo class method.",
        "usage": "@classmethod\ndef method(cls, ...): ...",
        "example": "class C: @classmethod def m(cls): return cls.__name__; C.m()  # 'C'"
    },
    "complex": {
        "meaning": "Hàm complex() tạo số phức.",
        "usage": "complex(real=0, imag=0)",
        "example": "print(complex(1, 2))  # (1+2j)"
    },
    "copyright": {
        "meaning": "Hàm copyright() in bản quyền Python.",
        "usage": "copyright()",
        "example": "copyright()  # In copyright info"
    },
    "credits": {
        "meaning": "Hàm credits() in danh sách đóng góp.",
        "usage": "credits()",
        "example": "credits()  # In credits"
    },
    "divmod": {
        "meaning": "Hàm divmod() trả (thương, dư).",
        "usage": "divmod(x, y)",
        "example": "print(divmod(10, 3))  # (3, 1)"
    },
    "exit": {
        "meaning": "Hàm exit() thoát interpreter.",
        "usage": "exit()",
        "example": "exit()  # Thoát"
    },
    "frozenset": {
        "meaning": "Hàm frozenset() tạo set immutable.",
        "usage": "frozenset([iterable])",
        "example": "print(frozenset([1,2,2]))  # frozenset({1, 2})"
    },
    "license": {
        "meaning": "Hàm license() in license Python.",
        "usage": "license()",
        "example": "license()  # In license info"
    },
    "list": {
        "meaning": "Hàm list() tạo list từ iterable.",
        "usage": "list([iterable])",
        "example": "print(list('abc'))  # ['a', 'b', 'c']"
    },
    "property": {
        "meaning": "Hàm property() tạo property.",
        "usage": "@property\ndef getter(self): ...",
        "example": "class C: @property def x(self): return self._x; c=C(); c.x  # Getter"
    },
    "quit": {
        "meaning": "Hàm quit() thoát interpreter.",
        "usage": "quit()",
        "example": "quit()  # Thoát"
    },
    "set": {
        "meaning": "Hàm set() tạo set.",
        "usage": "set([iterable])",
        "example": "print(set([1,2,2]))  # {1, 2}"
    },
    "staticmethod": {
        "meaning": "Hàm staticmethod() tạo static method.",
        "usage": "@staticmethod\ndef method(...): ...",
        "example": "class C: @staticmethod def m(): return 'static'; C.m()  # 'static'"
    },
    "super": {
        "meaning": "Hàm super() gọi superclass method.",
        "usage": "super().method()",
        "example": "class Child(Parent): def m(self): super().m()"
    },
    "tuple": {
        "meaning": "Hàm tuple() tạo tuple.",
        "usage": "tuple([iterable])",
        "example": "print(tuple([1,2]))  # (1, 2)"
    }
}

mind_map_json = json.dumps(mind_map_data)
glossary_json = json.dumps(glossary)

# Template HTML giữ nguyên layout fixed
html_template = """
<!DOCTYPE html>
<html>
<head>
    <title>Mind Map Học Python</title>
    <script src="https://unpkg.com/vis-network/standalone/umd/vis-network.min.js"></script>
    <style>
        body { margin: 0; }
        #mindmap { width: 60%; height: 100vh; float: left; border: 1px solid #ccc; box-sizing: border-box; }
        #glossary { position: fixed; top: 0; right: 0; width: 40%; height: 100vh; padding: 10px; overflow-y: auto; background-color: #fff; border-left: 1px solid #ccc; box-sizing: border-box; }
        #glossary table { width: 100%; border-collapse: collapse; }
        #glossary th, #glossary td { border: 1px solid #ddd; padding: 8px; }
        #glossary th { background-color: #f2f2f2; }
        .vis-label { font-size: 14px; font-weight: bold; }
    </style>
</head>
<body>
    <div id="mindmap"></div>
    <div id="glossary">
        <h2>Bảng Chú Giải</h2>
        <table>
            <tr><th>Tên Hàm</th><th>Ý Nghĩa</th><th>Cách Sử Dụng</th><th>Ví Dụ</th></tr>
            <tbody id="glossary-body"></tbody>
        </table>
    </div>
    <script>
        var fullData = {{ mind_map_json | safe }};
        var glossary = {{ glossary_json | safe }};
        var nodes = new vis.DataSet();
        var edges = new vis.DataSet();
        var expanded = new Set();

        // Hàm tìm node từ fullData bằng id (recursive)
        function findNode(id, data = fullData) {
            if (data.id === id) return data;
            if (data.children) {
                for (let child of data.children) {
                    let found = findNode(id, child);
                    if (found) return found;
                }
            }
            return null;
        }

        // Expand node: Thêm children nếu chưa expand
        function expandNode(nodeId) {
            let nodeData = findNode(nodeId);
            if (nodeData && nodeData.children && !expanded.has(nodeId)) {
                nodeData.children.forEach(child => {
                    nodes.add({ id: child.id, label: child.name, color: child.color || '#ffffff', shape: 'box' });
                    edges.add({ from: nodeId, to: child.id, arrows: 'to', smooth: { type: 'curvedCW' } });
                });
                expanded.add(nodeId);
            }
        }

        // Collapse node: Xóa children recursive
        function collapseNode(nodeId) {
            let nodeData = findNode(nodeId);
            if (nodeData && nodeData.children && expanded.has(nodeId)) {
                function removeChildren(id) {
                    let childData = findNode(id);
                    if (childData.children) {
                        childData.children.forEach(c => {
                            removeChildren(c.id);
                            nodes.remove(c.id);
                            edges.remove({ from: id, to: c.id });
                        });
                    }
                }
                removeChildren(nodeId);
                expanded.delete(nodeId);
            }
        }

        // Ban đầu chỉ add root
        nodes.add({ id: fullData.id, label: fullData.name, color: fullData.color, shape: 'box' });

        var container = document.getElementById('mindmap');
        var data = { nodes: nodes, edges: edges };
        var options = {
            layout: { hierarchical: { direction: 'LR', sortMethod: 'directed', shakeTowards: 'roots' } },
            physics: { enabled: true, hierarchicalRepulsion: { nodeDistance: 250 } },
            edges: { color: '#000000', width: 2 },
            nodes: { shape: 'box', font: { size: 16, face: 'arial' } },
            interaction: { hover: true, zoomView: true, dragView: true }
        };
        var network = new vis.Network(container, data, options);

        // Sự kiện click: Toggle expand/collapse, và show glossary nếu là hàm
        network.on('click', function(params) {
            if (params.nodes.length > 0) {
                var nodeId = params.nodes[0];
                var nodeData = findNode(nodeId);

                // Toggle expand/collapse nếu có children
                if (nodeData && nodeData.children && nodeData.children.length > 0) {
                    if (expanded.has(nodeId)) {
                        collapseNode(nodeId);
                    } else {
                        expandNode(nodeId);
                    }
                    network.fit();
                }

                // Show glossary nếu là hàm
                if (glossary[nodeId]) {
                    var info = glossary[nodeId];
                    var tbody = document.getElementById('glossary-body');
                    tbody.innerHTML = `
                        <tr>
                            <td>${nodeId}</td>
                            <td>${info.meaning}</td>
                            <td>${info.usage}</td>
                            <td><pre>${info.example}</pre></td>
                        </tr>
                    `;
                } else {
                    document.getElementById('glossary-body').innerHTML = '';
                }
            }
        });
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(html_template, mind_map_json=mind_map_json, glossary_json=glossary_json)

if __name__ == '__main__':
    app.run(debug=True)