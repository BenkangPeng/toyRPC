#include "callback_impl.h"
#include <iostream>

CppCallbackHandler::CppCallbackHandler(PythonFunc callback) : pyFunc(callback) {}

std::string CppCallbackHandler::process(const std::string& input) {

    std::cout << "C++: About to call back to Python function with: " << input << std::endl;
    
    // Call back to Python(pyFunc is a python function pointer)
    std::string result = pyFunc(input);
    
    std::cout << "C++: Python callback returned: " << result << std::endl;
    return result;
}