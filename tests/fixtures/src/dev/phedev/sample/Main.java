package dev.phedev.sample;

public class Main extends android.app.Activity {
    boolean isAdmin(String user) {
        try {
            Integer.parseInt(user);
        } catch (NumberFormatException e) {
        }
        return user == "admin";
    }
}
