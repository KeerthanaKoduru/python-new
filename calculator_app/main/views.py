from django.shortcuts import render

# Create your views here.

def calculator_view(request):
    result = None
    num1 = num2 = operation = ""

    if request.method == "POST":
        try:
            num1 = float(request.POST.get("num1"))
            num2 = float(request.POST.get("num2"))
            operation = request.POST.get("operation")

            if operation == "add":
                result = num1 + num2
            elif operation == "subtract":
                result = num1 - num2
            elif operation == "multiply":
                result = num1 * num2
            elif operation == "divide":
                if num2 != 0:
                    result = num1 / num2
                else:
                    result = "Error: Division by zero"
        except Exception as e:
            result = f"Error: {str(e)}"

    return render(request, "calculator.html", {
        "result": result,
        "num1": num1,
        "num2": num2,
        "operation": operation
    })
