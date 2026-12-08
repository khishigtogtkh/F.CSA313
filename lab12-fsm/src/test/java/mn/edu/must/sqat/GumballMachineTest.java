package mn.edu.must.sqat;

import org.junit.jupiter.api.Test;

import static mn.edu.must.sqat.GumballMachine.State.IDLE;
import static mn.edu.must.sqat.GumballMachine.State.READY;
import static mn.edu.must.sqat.GumballMachine.State.SOLD_OUT;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

class GumballMachineTest {

    @Test
    void startsIdleWithStock() {
        GumballMachine machine = new GumballMachine(3);
        assertEquals(IDLE, machine.getState());
        assertEquals(3, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void startsSoldOutWithoutStock() {
        GumballMachine machine = new GumballMachine(0);
        assertEquals(SOLD_OUT, machine.getState());
        assertEquals(0, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void idleInsertCoinBecomesReady() {
        GumballMachine machine = new GumballMachine(3);

        assertTrue(machine.insertCoin());
        assertEquals(READY, machine.getState());
        assertEquals(3, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void idleEjectCoinIsIgnored() {
        GumballMachine machine = new GumballMachine(3);

        assertFalse(machine.ejectCoin());
        assertEquals(IDLE, machine.getState());
        assertEquals(3, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void idleTurnCrankIsIgnored() {
        GumballMachine machine = new GumballMachine(3);

        assertFalse(machine.turnCrank());
        assertEquals(IDLE, machine.getState());
        assertEquals(3, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void idleRefillAddsStock() {
        GumballMachine machine = new GumballMachine(3);

        assertTrue(machine.refill(2));
        assertEquals(IDLE, machine.getState());
        assertEquals(5, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void readyInsertCoinRejectsExtraCoin() {
        GumballMachine machine = new GumballMachine(3);
        machine.insertCoin();

        assertFalse(machine.insertCoin());
        assertEquals(READY, machine.getState());
        assertEquals(3, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void readyEjectCoinBecomesIdle() {
        GumballMachine machine = new GumballMachine(3);
        machine.insertCoin();

        assertTrue(machine.ejectCoin());
        assertEquals(IDLE, machine.getState());
        assertEquals(3, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void readyTurnCrankWithStockLeftBecomesIdle() {
        GumballMachine machine = new GumballMachine(3);
        machine.insertCoin();

        assertTrue(machine.turnCrank());
        assertEquals(IDLE, machine.getState());
        assertEquals(2, machine.getGumballs());
        assertEquals(1, machine.getDispensed());
    }

    @Test
    void readyTurnCrankWithLastGumballSellsOut() {
        GumballMachine machine = new GumballMachine(1);
        machine.insertCoin();

        assertTrue(machine.turnCrank());
        assertEquals(SOLD_OUT, machine.getState());
        assertEquals(0, machine.getGumballs());
        assertEquals(1, machine.getDispensed());
    }

    @Test
    void readyRefillAddsStock() {
        GumballMachine machine = new GumballMachine(3);
        machine.insertCoin();

        assertTrue(machine.refill(2));
        assertEquals(READY, machine.getState());
        assertEquals(5, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void soldOutInsertCoinRejectsCoin() {
        GumballMachine machine = new GumballMachine(0);

        assertFalse(machine.insertCoin());
        assertEquals(SOLD_OUT, machine.getState());
        assertEquals(0, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void soldOutEjectCoinIsIgnored() {
        GumballMachine machine = new GumballMachine(0);

        assertFalse(machine.ejectCoin());
        assertEquals(SOLD_OUT, machine.getState());
        assertEquals(0, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void soldOutTurnCrankIsIgnored() {
        GumballMachine machine = new GumballMachine(0);

        assertFalse(machine.turnCrank());
        assertEquals(SOLD_OUT, machine.getState());
        assertEquals(0, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void soldOutRefillBecomesIdle() {
        GumballMachine machine = new GumballMachine(0);

        assertTrue(machine.refill(2));
        assertEquals(IDLE, machine.getState());
        assertEquals(2, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void dispensingLastGumballClearsCoin() {
        GumballMachine machine = new GumballMachine(1);

        assertTrue(machine.insertCoin());
        assertTrue(machine.turnCrank());
        assertEquals(SOLD_OUT, machine.getState());
        assertFalse(machine.hasCoin(), "I3: SOLD_OUT must have no coin");
    }
}
