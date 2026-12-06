import java.io.*;
import javax.servlet.*;
import javax.servlet.http.*;

public class LoginServlet extends HttpServlet {

    // Handles HTTP GET requests to set cookies for user credentials
    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        response.setContentType("text/html");

        // Create a cookie for storing user credentials
        Cookie user1 = new Cookie("user1", "pwd1");
        Cookie user2 = new Cookie("user2", "pwd2");
        Cookie user3 = new Cookie("user3", "pwd3");
        Cookie user4 = new Cookie("user4", "pwd4");

        // Set the max age for cookies (optional, 1 day here)
        user1.setMaxAge(24 * 60 * 60);
        user2.setMaxAge(24 * 60 * 60);
        user3.setMaxAge(24 * 60 * 60);
        user4.setMaxAge(24 * 60 * 60);

        // Add cookies to the response
        response.addCookie(user1);
        response.addCookie(user2);
        response.addCookie(user3);
        response.addCookie(user4);

        // Respond to the client
        PrintWriter out = response.getWriter();
        out.println("<h2>Cookies have been set for users.</h2>");
        out.println("<a href='login.html'>Go to Login</a>");
    }

    // Handles HTTP POST requests to authenticate user
    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
        response.setContentType("text/html");

        // Read user input from the login form
        String userId = request.getParameter("userid");
        String password = request.getParameter("password");

        // Retrieve cookies from the client
        Cookie[] cookies = request.getCookies();
        boolean isAuthenticated = false;

        if (cookies != null) {
            for (Cookie cookie : cookies) {
                if (cookie.getName().equals(userId) && cookie.getValue().equals(password)) {
                    isAuthenticated = true;
                    break;
                }
            }
        }

        // Generate the response based on authentication
        PrintWriter out = response.getWriter();
        if (isAuthenticated) {
            out.println("<h2>Welcome, " + userId + "!</h2>");
        } else {
            out.println("<h2>Invalid credentials. Please try again.</h2>");
            out.println("<a href='login.html'>Back to Login</a>");
        }
    }
}
