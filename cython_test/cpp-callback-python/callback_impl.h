#ifndef CALLBACK_IMPL_H
#define CALLBACK_IMPL_H

#include <string>

// define the type of the callback function
typedef std::string (*PythonFunc)(std::string);


class CppCallbackHandler {
private:
    // Store the python function pointer
    PythonFunc pyFunc;

public:
    CppCallbackHandler(PythonFunc pyFunc_);
    std::string process(const std::string& input);
};

#endif // CALLBACK_IMPL_H