import java.util.Scanner;
public class classificação{
    public static void main(String[] args) {
       Scanner teclado = new Scanner(System.in);
       int idade = teclado.nextInt();
       String tipo;
       switch (idade){
        case 5, 6, 7: 
            tipo = "infantil";
        break;
        case 11, 12, 13:
            tipo = "infantojuvenil";
        break;
        default:
        tipo = "Preguiça";
       }
       System.out.println("A classe é " + tipo );
       teclado.close();
    }
}
