def allo(hra, ta, da):
    return hra + ta + da
def ded(loan, pt):
    return loan + pt
def g_salary(basic_salary, total_allowances):
    return basic_salary + total_allowances
def netsal(g_salary, ded):
    return g_salary - ded
def main():
    emp_id = input("Enter Employee ID: ")
    basic_salary = float(input("Enter Basic Salary: "))
    hra = float(input("Enter HRA: "))
    ta = float(input("Enter TA: "))
    da = float(input("Enter DA: "))
    loan = float(input("Enter Loan Deduction: "))
    pt = float(input("Enter PT Deduction: "))
    total_allowances = allo(hra, ta, da)
    gross = g_salary(basic_salary, total_allowances)
    total_deductions = ded(loan, pt)
    net_salary = netsal(gross, total_deductions)
    print("\n" + "=" * 135)
    print(f"{'Emp ID':<10} {'Basic':<12} {'HRA':<10} {'TA':<10} {'DA':<10} {'Allowances':<12} {'Gross Sal':<12} {'Loan':<10} {'PT':<10} {'Total Ded':<12} {'Net Salary':<12}")
    print("=" * 135)
    print(f"{emp_id:<10} {basic_salary:<12.2f} {hra:<10.2f} {ta:<10.2f} {da:<10.2f} {total_allowances:<12.2f} {gross:<12.2f} {loan:<10.2f} {pt:<10.2f} {total_deductions:<12.2f} {net_salary:<12.2f}")
    print("=" * 135)
if __name__ == "__main__":
    main()
