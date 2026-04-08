STANDARD_HOURS_PER_WEEK = 40    
OVERTIME_MULTIPLIER     = 1.5    

TAX_SLABS = [
    (0,       250_000,  0.00),   # 0%  up to ₹2.5 L
    (250_000, 500_000,  0.05),   # 5%  ₹2.5 L – ₹5 L
    (500_000, 750_000,  0.10),   # 10% ₹5 L  – ₹7.5 L
    (750_000, 1_000_000,0.15),   # 15% ₹7.5 L – ₹10 L
    (1_000_000,1_250_000,0.20),  # 20% ₹10 L – ₹12.5 L
    (1_250_000,1_500_000,0.25),  # 25% ₹12.5 L – ₹15 L
    (1_500_000, float('inf'),0.30),  # 30% above ₹15 L
]

CURRENCY = "₹"

def get_positive_float(prompt: str) -> float:
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("  ✗  Value cannot be negative. Please try again.")
            else:
                return value
        except ValueError:
            print("  ✗  Invalid input. Please enter a numeric value.")


def get_non_negative_float(prompt: str) -> float:
    return get_positive_float(prompt)


def calculate_gross_salary(hourly_wage: float,
                            hours_worked: float,
                            overtime_hours: float) -> tuple[float, float, float]:
   
    regular_hours = max(0.0, hours_worked - overtime_hours)
    regular_pay   = regular_hours * hourly_wage

    overtime_pay  = overtime_hours * hourly_wage * OVERTIME_MULTIPLIER

    gross_salary  = regular_pay + overtime_pay
    return regular_pay, overtime_pay, gross_salary


def calculate_tax(annual_gross: float) -> float:
   
    tax = 0.0
    for lower, upper, rate in TAX_SLABS:
        if annual_gross <= lower:
            break
        taxable_in_slab = min(annual_gross, upper) - lower
        tax += taxable_in_slab * rate
    return tax


def format_currency(amount: float) -> str:
    return f"{CURRENCY}{amount:>12,.2f}"


def compute_payslip(employee_name: str,
                    hourly_wage: float,
                    hours_worked: float,
                    overtime_hours: float) -> dict:
   
    regular_pay, overtime_pay, gross_salary = calculate_gross_salary(
        hourly_wage, hours_worked, overtime_hours
    )

    annual_gross     = gross_salary * 12
    annual_tax       = calculate_tax(annual_gross)
    monthly_tax      = annual_tax / 12

    net_salary = gross_salary - monthly_tax

    return {
        "employee_name" : employee_name,
        "hourly_wage"   : hourly_wage,
        "hours_worked"  : hours_worked,
        "overtime_hours": overtime_hours,
        "regular_pay"   : regular_pay,
        "overtime_pay"  : overtime_pay,
        "gross_salary"  : gross_salary,
        "monthly_tax"   : monthly_tax,
        "net_salary"    : net_salary,
    }

def print_payslip(data: dict) -> None:
    """Pretty-print a formatted payslip to the console."""
    line  = "=" * 50
    dline = "-" * 50

    print(f"\n{line}")
    print(f"{'SALARY SLIP':^50}")
    print(f"{line}")
    print(f"  Employee  : {data['employee_name']}")
    print(f"  Hourly Rate : {format_currency(data['hourly_wage'])}")
    print(f"  Hours Worked: {data['hours_worked']:.2f} hrs")
    print(f"  Overtime Hrs: {data['overtime_hours']:.2f} hrs")
    print(dline)
    print(f"  Regular Pay     : {format_currency(data['regular_pay'])}")
    print(f"  Overtime Pay    : {format_currency(data['overtime_pay'])}")
    print(f"  {'─'*36}")
    print(f"  GROSS SALARY    : {format_currency(data['gross_salary'])}")
    print(dline)
    print(f"  Tax Deduction   : {format_currency(data['monthly_tax'])}")
    print(dline)
    print(f"  NET SALARY      : {format_currency(data['net_salary'])}")
    print(f"{line}\n")

def main() -> None:
    print("=" * 50)
    print("     PYTHON SALARY CALCULATOR")
    print("     Alliance University – Micro-Project")
    print("=" * 50)

    while True:
        print("\nEnter employee details (or press Ctrl+C to exit):\n")

        employee_name  = input("  Employee Name       : ").strip() or "Employee"
        hourly_wage    = get_positive_float("  Hourly Wage (₹)     : ")
        hours_worked   = get_positive_float("  Total Hours Worked  : ")

        while True:
            overtime_hours = get_non_negative_float("  Overtime Hours       : ")
            if overtime_hours > hours_worked:
                print(f"  ✗  Overtime ({overtime_hours} hrs) cannot exceed "
                      f"total hours worked ({hours_worked} hrs).")
            else:
                break

        payslip = compute_payslip(employee_name, hourly_wage,
                                   hours_worked, overtime_hours)
        print_payslip(payslip)

        again = input("  Calculate for another employee? (y/n): ").strip().lower()
        if again != 'y':
            print("\n  Thank you for using the Salary Calculator. Goodbye!\n")
            break



if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n  Session ended by user. Goodbye!\n")

