package aoc2016.day15

import java.io.File

data class Disc(val id:Int, val size:Int, val initial:Int) {
    fun getPosition(t:Int) : Int {
        return (initial+t)%size
    }
}

fun isPassable(discs: List<Disc>, t:Int): Boolean {
    val impassableDiscs = discs.filter{d -> d.getPosition(t+d.id)!=0}
    return impassableDiscs.isEmpty()
}

fun solve(discs:List<Disc>, t0 : Int) : Int {
    var t = t0
    while (!isPassable(discs, t)) t++
    return t
}


// One disc per line: "Disc #1 has 5 positions; at time=0, it is at position 4."
fun readDiscs(fname: String): List<Disc> {
    val pattern = Regex("""Disc #(\d+) has (\d+) positions; at time=0, it is at position (\d+)\.""")
    return File(fname).readLines().filter { it.isNotBlank() }.map { line ->
        val (id, size, initial) = pattern.find(line)!!.destructured
        Disc(id.toInt(), size.toInt(), initial.toInt())
    }
}
