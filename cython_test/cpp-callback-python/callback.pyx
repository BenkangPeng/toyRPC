from libcpp.string cimport string

ctypedef string (*PythonFunc)(string)

cdef extern from "callback_impl.h":
    cdef cppclass CppCallbackHandler:
        CppCallbackHandler(PythonFunc pyFunc_)
        string process(const string& input)

# use a global variable to store the python function pointer
cdef object pyFunc = None

cdef string pyFuncWrapper(string input):
    global pyFunc
    if pyFunc is None:
        raise RuntimeError("Python callback function is not set")
    return pyFunc(input.decode('utf-8')).encode('utf-8')


cdef class PyCallbackHandler:
    cdef CppCallbackHandler* _handler
    
    def __cinit__(self, pyfunc):
        global pyFunc
        pyFunc = pyfunc
        self._handler = new CppCallbackHandler(pyFuncWrapper)

    def __dealloc__(self):
        del self._handler

    def process(self, input_str):
        cdef string input = input_str.encode('utf-8')
        cdef string result = self._handler.process(input)
        return result.decode('utf-8')
    