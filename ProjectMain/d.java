// Obfuscated Java Code
class Ab {
    int a1, b2;

    Ab(int x1, int y2) {
        this.a1 = x1;
        this.b2 = y2;
    }

    int zzx() {
        // Fake condition removed
        return a1 + b2;
    }
}

public class d {

    // Decrypt XOR-encrypted string
    static String decrypt(int[] arr, int key) {
        StringBuilder sb = new StringBuilder();
        for (int x : arr) sb.append((char)(x ^ key));
        return sb.toString();
    }

    // Method with fake condition removed
    static int f1(int a1, int b2) {
        // Contradictory fake removed
        return a1 * b2;
    }

    public static void main(String[] args) {
        Ab o1 = new Ab(5, 7);
        int res1 = o1.zzx();
        int res2 = f1(3, 4);

        // Fake block removed

        System.out.println("Result: " + (res1 + res2));

        int[] enc = {98, 79, 70, 70, 69}; // XOR-encrypted "Hello"
        System.out.println("Result: " + decrypt(enc, 42));
    }
}
