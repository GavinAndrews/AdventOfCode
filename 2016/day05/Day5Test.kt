package aoc2016.day05

import java.io.File

import org.junit.Assert
import org.junit.Test

class Day5Test {
    @Test
    fun solveDay5ExamplePart1() {
        val result = part1("abc")
        Assert.assertEquals("18f47a30", result.toLowerCase())
    }

    @Test
    fun solveDay5ExamplePart2() {
        val result = part2("abc")
        Assert.assertEquals("05ace8e3", result.toLowerCase())
    }

    @Test
    fun solveDay5Part1() {
        val result = part1(File("main/aoc2016/day05/input.txt").readText().trim())
        Assert.assertEquals("f97c354d", result.toLowerCase())
    }

    @Test
    fun solveDay5Part2() {
        val result = part2(File("main/aoc2016/day05/input.txt").readText().trim())
        Assert.assertEquals("863dde27", result.toLowerCase())
    }
}
