/**
 * Java Bean for Employee Information
 * Attributes: EmpID, Name, Salary, Designation, Department
 * Follows Java Bean conventions: private properties, no-arg constructor, getters/setters, serializable
 */
public class Employee {
    private int empId;
    private String name;
    private double salary;
    private String designation;
    private String department;

    // Default constructor
    public Employee() {
    }

    // Parameterized constructor
    public Employee(int empId, String name, double salary, String designation, String department) {
        this.empId = empId;
        this.name = name;
        this.salary = salary;
        this.designation = designation;
        this.department = department;
    }

    // Getter and setter methods
    public int getEmpId() {
        return empId;
    }

    public void setEmpId(int empId) {
        this.empId = empId;
    }

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    public double getSalary() {
        return salary;
    }

    public void setSalary(double salary) {
        this.salary = salary;
    }

    public String getDesignation() {
        return designation;
    }

    public void setDesignation(String designation) {
        this.designation = designation;
    }

    public String getDepartment() {
        return department;
    }

    public void setDepartment(String department) {
        this.department = department;
    }

    // Overriding toString() method for better representation
    @Override
    public String toString() {
        return "Employee{" +
                "empId=" + empId +
                ", name='" + name + '\'' +
                ", salary=" + salary +
                ", designation='" + designation + '\'' +
                ", department='" + department + '\'' +
                '}';
    }
}
