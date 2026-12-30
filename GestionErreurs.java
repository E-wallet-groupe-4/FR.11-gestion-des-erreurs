import java.util.Scanner;
import java.util.Set;

public class GestionErreurs {

    static final Set<String> DEVISES_AUTORISEES = Set.of("XAF", "USD", "EUR");

    static boolean validerMontant(double montant, String devise) {
        if (montant == 0) {
            System.out.println("Montant nul : l'opération est rejetée");
            return false;
        }
        if (montant < 0) {
            System.out.println("Montant négatif : l'opération est rejetée");
            return false;
        }
        if (!DEVISES_AUTORISEES.contains(devise)) {
            System.out.println("Devise non autorisée : " + devise + ". Seules XAF, USD et EUR sont acceptées");
            return false;
        }
        return true;
    }

    static void exempleTransfert() {
        Scanner sc = new Scanner(System.in);
        try {
            System.out.print("Montant : ");
            double montant = Double.parseDouble(sc.nextLine());
            System.out.print("Devise : ");
            String devise = sc.nextLine().trim().toUpperCase();

            if (validerMontant(montant, devise)) {
                System.out.println("Transfert accepté : " + montant + " " + devise);
            }
        } catch (NumberFormatException e) {
            System.out.println("Montant invalide : entre un nombre, ex. 1000");
        }
    }

    public static void main(String[] args) {
        validerMontant(0, "XAF");      // TR01
        validerMontant(-500, "XAF");   // TR02
        validerMontant(1000, "GBP");   // devise non autorisée
        exempleTransfert();            // TR03 si tu tapes des lettres
    }
}