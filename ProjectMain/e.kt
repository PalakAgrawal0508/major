// Obfuscated Kotlin Code
class Ab(private val a1: Int, private val b2: Int) {
    fun zzx(): Int {
        if (false) { // Fake condition
            return -123
        }
        return a1 + b2
    }
}

fun f1(a1: Int, b2: Int): Int {
    if (a1 > 1000 && a1 < 500) { // Contradictory fake
        return -1
    }
    return a1 * b2
}

fun decrypt(arr: IntArray, key: Int): String {
    return arr.map { (it xor key).toChar() }.joinToString("")
}

fun work(a: Int, b: Int): Int {
    if (a > 1000 && a < 500) { // Fake
        return -999
    }
    return a - b
}

fun main() {
    val o1 = Ab(5, 7)
    val res1 = o1.zzx()
    val res2 = f1(3, 4)

    if (false) { // Fake block
        println("Never executed")
    }

    println("Result: ${res1 + res2}")

    val enc = intArrayOf(98,79,70,70,69) // "Hello"
    if (false) println("Impossible")
    println("Result: ${work(50, 20)} ${decrypt(enc,42)}")
}
