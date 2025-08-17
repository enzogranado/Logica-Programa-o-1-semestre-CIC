import java.util.Scanner;

public class OperadosTernario {
    public static void main(String[] args) {
        var teclado = new Scanner(System.in);
        System.out.println("Digite sua idade: ");
        int idade = teclado.nextInt();
        String detran;
        detran = idade>=18 ? "Vc pode dirigir" : "Vc não pode dirigir"; 
        System.out.println(detran);
        teclado.close(); 
        System.out.println("Digite o numero do mês: ");
        int mes = teclado.nextInt(); 
        switch (mes){
            case 1:
                System.out.println("Janeiro");
                break;
            case 2: 
                System.out.println("Fevereiro");
                break;
            case 3: 
                System.out.println("Março");
                break; 
            case 4: 
                System.out.println("Abril (te amo Julia Ruegger nascimento)");
                break; 
            default: 
                System.out.println("Preguiça, use outro software");
        }
        
    
}
}
