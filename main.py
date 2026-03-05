import builtins
from forbiddenfruit import curse

# -------------------
# builtins methods
# -------------------

builtin_mapping = {
    "พิมพ์": "print",
    "ค่าสัมบูรณ์": "abs",
    "ทั้งหมดจริง": "all",
    "มีจริง": "any",
    "แปลงascii": "ascii",
    "ไบนารี": "bin",
    "บูลีน": "bool",
    "ไบต์อาเรย์": "bytearray",
    "ไบต์": "bytes",
    "เรียกได้ไหม": "callable",
    "อักขระ": "chr",
    "เมธอดคลาส": "classmethod",
    "คอมไพล์": "compile",
    "จำนวนเชิงซ้อน": "complex",
    "ลบแอตทริบิวต์": "delattr",
    "ดิกชันนารี": "dict",
    "ดูโครงสร้าง": "dir",
    "หารเอาเศษ": "divmod",
    "ลำดับพร้อมดัชนี": "enumerate",
    "ประเมิน": "eval",
    "รันโค้ด": "exec",
    "กรอง": "filter",
    "ทศนิยม": "float",
    "จัดรูปแบบ": "format",
    "โฟรเซนเซต": "frozenset",
    "เอาแอตทริบิวต์": "getattr",
    "โกลบอล": "globals",
    "มีแอตทริบิวต์": "hasattr",
    "แฮช": "hash",
    "ช่วยเหลือ": "help",
    "เลขฐาน16": "hex",
    "ไอดี": "id",
    "รับค่า": "input",
    "จำนวนเต็ม": "int",
    "เป็นอินสแตนซ์ไหม": "isinstance",
    "เป็นซับคลาสไหม": "issubclass",
    "ตัววน": "iter",
    "ความยาว": "len",
    "รายการ": "list",
    "โลคอล": "locals",
    "แมพ": "map",
    "มากสุด": "max",
    "มุมมองหน่วยความจำ": "memoryview",
    "น้อยสุด": "min",
    "ถัดไป": "next",
    "อ็อบเจกต์": "object",
    "ฐาน8": "oct",
    "เปิดไฟล์": "open",
    "รหัสอักขระ": "ord",
    "ยกกำลัง": "pow",
    "คุณสมบัติ": "property",
    "ช่วง": "range",
    "ตัวแทน": "repr",
    "กลับลำดับ": "reversed",
    "ปัดเศษ": "round",
    "เซต": "set",
    "ตั้งค่าแอตทริบิวต์": "setattr",
    "สไลซ์": "slice",
    "เรียง": "sorted",
    "เมธอดสแตติก": "staticmethod",
    "ข้อความ": "str",
    "ผลรวม": "sum",
    "ซูเปอร์": "super",
    "ทูเพิล": "tuple",
    "ชนิด": "type",
    "ตัวแปร": "vars",
    "รวมลำดับ": "zip",
}

# สร้าง function อัตโนมัติ
def make_builtin(name):
    def func(*args, **kwargs):
        return getattr(builtins, name)(*args, **kwargs)
    return func

for thai, eng in builtin_mapping.items():
    globals()[thai] = make_builtin(eng)

# -------------------
# string methods
# -------------------

string_mapping = {
    "ตัวใหญ่ตัวแรก": "capitalize",
    "ตัวเล็กทั้งหมด": "casefold",
    "จัดกลาง": "center",
    "นับ": "count",
    "เข้ารหัส": "encode",
    "ลงท้ายด้วย": "endswith",
    "ขยายแท็บ": "expandtabs",
    "ค้นหา": "find",
    "จัดรูปแบบ": "format",
    "จัดรูปแบบจากแผนที่": "format_map",
    "ตำแหน่ง": "index",
    "เป็นตัวอักษรหรือตัวเลข": "isalnum",
    "เป็นตัวอักษร": "isalpha",
    "เป็นascii": "isascii",
    "เป็นเลขฐานสิบ": "isdecimal",
    "เป็นตัวเลข": "isdigit",
    "เป็นตัวระบุ": "isidentifier",
    "ตัวเล็กทั้งหมดไหม": "islower",
    "เป็นตัวเลขจริง": "isnumeric",
    "พิมพ์ได้": "isprintable",
    "เป็นช่องว่าง": "isspace",
    "เป็นไตเติล": "istitle",
    "ตัวใหญ่ทั้งหมดไหม": "isupper",
    "เชื่อม": "join",
    "จัดชิดซ้าย": "ljust",
    "ตัวเล็ก": "lower",
    "ตัดซ้าย": "lstrip",
    "สร้างตารางแปล": "maketrans",
    "แบ่งส่วน": "partition",
    "แทนที่": "replace",
    "ค้นหาย้อน": "rfind",
    "ตำแหน่งย้อน": "rindex",
    "จัดชิดขวา": "rjust",
    "แบ่งส่วนย้อน": "rpartition",
    "แยกย้อน": "rsplit",
    "ตัดขวา": "rstrip",
    "แยก": "split",
    "แยกบรรทัด": "splitlines",
    "เริ่มต้นด้วย": "startswith",
    "ตัดขอบ": "strip",
    "สลับตัวพิมพ์": "swapcase",
    "ทำไตเติล": "title",
    "แปลข้อความ": "translate",
    "ตัวใหญ่": "upper",
    "เติมศูนย์": "zfill"
}

def make_method(name):
    def method(self, *args, **kwargs):
        return getattr(self, name)(*args, **kwargs)
    return method

for thai, eng in string_mapping.items():
    curse(str, thai, make_method(eng))

# -------------------
# array methods
# -------------------

array_mapping = {
    "เพิ่ม": "append",
    "ล้าง": "clear",
    "คัดลอก": "copy",
    "นับ": "count",
    "ขยาย": "extend",
    "ตำแหน่ง": "index",
    "แทรก": "insert",
    "ดึงออก": "pop",
    "ลบ": "remove",
    "กลับ": "reverse",
    "เรียง": "sort"
}

for thai, eng in array_mapping.items():
    def make_func(method):
        def func(self, *args, **kwargs):
            return getattr(self, method)(*args, **kwargs)
        return func
    
    curse(list, thai, make_func(eng))