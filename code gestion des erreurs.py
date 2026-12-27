from decimal import Decimal, InvalidOperation

DEVISES_AUTORISEES = {"XAF", "USD", "EUR"}

class ErreurMetier(Exception):
    """Erreur affichable à l'utilisateur, aucun solde modifié."""
    pass

class MontantInvalide(ErreurMetier): pass          
class SoldeInsuffisant(ErreurMetier): pass         
class DeviseNonAutorisee(ErreurMetier): pass       
class PortefeuilleInvalide(ErreurMetier): pass     
class TauxAbsent(ErreurMetier): pass               
class EchecTransaction(ErreurMetier): pass         

def valider_montant(valeur) -> Decimal:
    try:
        montant = Decimal(str(valeur).replace(",", "."))
    except (InvalidOperation, ValueError):
        raise MontantInvalide("Montant invalide : entre un nombre, ex. 1000")
    if montant == 0:
        raise MontantInvalide("Montant nul : l'opération est rejetée")
    if montant < 0:
        raise MontantInvalide("Montant négatif : l'opération est rejetée")
    return montant

def valider_devise(devise: str) -> str:
    devise = str(devise).strip().upper()
    if devise not in DEVISES_AUTORISEES:
        raise DeviseNonAutorisee(
            f"Devise non autorisée : {devise}. Seules XAF, USD et EUR sont acceptées")
    return devise

def valider_portefeuilles(source, cible):
    if source is None or cible is None:
        raise PortefeuilleInvalide("Destinataire ou portefeuille invalide")
    if source["id_wallet"] == cible["id_wallet"]:
        raise PortefeuilleInvalide("Source et cible identiques : transfert impossible")

def valider_taux(source_currency, target_currency, taux):
    if source_currency == target_currency:
        return Decimal("1")
    if taux is None or Decimal(str(taux)) <= 0:
        raise TauxAbsent(
            f"Taux absent ou non valide pour {source_currency} -> {target_currency}")
    return Decimal(str(taux))

def valider_solde(solde, montant, frais, taxe, devise):
    debit_total = montant + frais + taxe
    if Decimal(str(solde)) < debit_total:
        raise SoldeInsuffisant(
            f"Solde insuffisant : il faut {debit_total} {devise} "
            f"(montant {montant} + frais {frais} + taxe {taxe}), "
            f"solde actuel {solde} {devise}")
    return debit_total


def exemple_transfert():
    try:
        m = input("Montant : ")
        montant = valider_montant(m)
        d = input("Devise : ")
        devise = valider_devise(d)
        frais = Decimal("125")
        taxe = Decimal("24")
        solde = Decimal("1100")
        valider_solde(solde, montant, frais, taxe, devise)
        print("Validation OK")
    except ErreurMetier as e:
        print("Rejete :", e)

if __name__ == "__main__":
    for test in [0, -500, "abc"]:
        try:
            valider_montant(test)
        except ErreurMetier as e:
            print(e)
    exemple_transfert()