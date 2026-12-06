import java.io.*;
import java.sql.*;
import javax.servlet.*;
import javax.servlet.http.*;

public class RegisterServlet extends HttpServlet {

    // Database connection details
    private static final String JDBC_URL = "jdbc:mysql://localhost:3306/user_database";
    private static final String JDBC_USER = "aditya";
    private static final String JDBC_PASSWORD = "aditya_eight";

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        response.setContentType("text/html");

        // Read form data
        String name = request.getParameter("name");
        String password = request.getParameter("password");
        String email = request.getParameter("email");
        String phone = request.getParameter("phone");

        PrintWriter out = response.getWriter();

        try (Connection connection = DriverManager.getConnection(JDBC_URL, JDBC_USER, JDBC_PASSWORD)) {
            // Insert user data into the database
            String insertQuery = "INSERT INTO users (name, password, email_id, phone_number) VALUES (?, ?, ?, ?)";
            PreparedStatement preparedStatement = connection.prepareStatement(insertQuery);
            preparedStatement.setString(1, name);
            preparedStatement.setString(2, password);
            preparedStatement.setString(3, email);
            preparedStatement.setString(4, phone);

            int rows = preparedStatement.executeUpdate();
            if (rows > 0) {
                out.println("<h2>Registration Successful!</h2>");
            } else {
                out.println("<h2>Registration Failed. Try again!</h2>");
            }

            // Display all users
            out.println("<h2>Registered Users:</h2>");
            String selectQuery = "SELECT name, email_id, phone_number FROM users";
            Statement statement = connection.createStatement();
            ResultSet resultSet = statement.executeQuery(selectQuery);

            out.println("<table border='1'><tr><th>Name</th><th>Email ID</th><th>Phone Number</th></tr>");
            while (resultSet.next()) {
                out.println("<tr><td>" + resultSet.getString("name") + "</td><td>" +
                        resultSet.getString("email_id") + "</td><td>" +
                        resultSet.getString("phone_number") + "</td></tr>");
            }
            out.println("</table>");

        } catch (SQLException e) {
            e.printStackTrace();
            out.println("<h2>Error: " + e.getMessage() + "</h2>");
        }
    }
}
