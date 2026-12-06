/**
 * Main execution class to instantiate and test Employee JavaBean
 */
public class EmployeeMain {
    public static void main(String[] args) {
        Employee employee = new Employee(101, "Dev Srivastav", 80000.0, "Software Engineer", "CSE");
        System.out.println(employee);
    }
}
