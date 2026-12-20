package aoc2016.day16

import java.io.File

import org.junit.Assert
import org.junit.Test

class Day16Test {

    @Test
    fun solveDay16Part1() {
        val solution = solve(File("main/aoc2016/day16/input.txt").readText().trim(),272)
        Assert.assertEquals("10010110010011110", solution)
    }

    @Test
    fun solveDay16Part2() {
        val solution = solve(File("main/aoc2016/day16/input.txt").readText().trim(),35651584)
        Assert.assertEquals("01101011101100011", solution)
    }
}