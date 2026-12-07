import org.kimble365.reader.re.numbers.*;
import java.math.*;
import java.util.concurrent.*;

/** Tests run without the reference JAR; no original runtime dependency. */
public class IndependentTest {
 static int checks;
 static void equal(Object a,Object b){checks++;if(!a.equals(b))throw new AssertionError(a+" != "+b);}
 static void numberError(Runnable r,String message){checks++;try{r.run();throw new AssertionError("Expected NumberFormatException");}catch(NumberFormatException e){if(!message.equals(e.getMessage()))throw new AssertionError(e);}}
 public static void main(String[] args)throws Exception {
  equal(Double.doubleToRawLongBits(DoubleParserRE.parseDouble("-0")),Long.MIN_VALUE);
  equal(Float.floatToRawIntBits(FloatParserRE.parseFloat("-0.0")),Integer.MIN_VALUE);
  equal(DoubleParserRE.parseDouble("0x1.8p1"),3.0);
  equal(FloatParserRE.parseFloat("16777217"),16777216.0f);
  equal(DecimalParserRE.parseBigDecimal("1.2300").scale(),4);
  equal(DecimalParserRE.parseBigDecimal("1.2300").unscaledValue(),new BigInteger("12300"));
  numberError(()->DecimalParserRE.parseBigDecimal("1e2147483648"),"value exceeds limits");
  numberError(()->DecimalParserRE.parseBigDecimal("0e2147483648"),"value exceeds limits");
  numberError(()->DecimalParserRE.parseBigDecimal("١"),"illegal syntax");
  numberError(()->IntegerParserRE.parseBigInteger("1234567.",16),"illegal syntax");
  numberError(()->DoubleParserRE.parseDouble("1_000"),"illegal syntax");
  equal(IntegerParserRE.parseBigInteger("!10?".toCharArray(),1,2,2),BigInteger.valueOf(2));
  // Deliberately visible legacy CharSequence end-index quirk, not a hidden mismatch.
  equal(IntegerParserRE.parseBigInteger("!10?",1,2,2),BigInteger.ONE);
  equal(IntegerParserRE.parseBigInteger("١",2),BigInteger.ONE);
  equal(DoubleParserRE.parseDouble(new StringBuilder("!2.5?"),1,3),2.5);
  equal(IntegerParserRE.parseBigInteger("02eDF241E3D",16),new BigInteger("201312181821"));
  equal(IntegerParserRE.parseBigInteger("C25CCdeF49".toCharArray(),16),new BigInteger("834780655433"));
  numberError(()->DecimalParserRE.parseBigDecimal("1e2147483648x"),"illegal syntax");
  numberError(()->DecimalParserRE.parseBigDecimal("1e+"),"illegal syntax");
  equal(DecimalParserRE.parseBigDecimal("1e00000000000000000000001"),new BigDecimal("1e1"));
  equal(DecimalParserRE.parseBigDecimal("!1.2300?",1,6),new BigDecimal("1.2300"));
  ExecutorService pool=Executors.newFixedThreadPool(4);
  try {java.util.List<Future<Boolean>> results=new java.util.ArrayList<>();
   for(int i=0;i<1000;i++)results.add(pool.submit(()->DoubleParserRE.parseDouble("1.25")==1.25 && DecimalParserRE.parseBigDecimal("12.50").scale()==2));
   for(Future<Boolean> f:results)equal(f.get(),true);
  }finally{pool.shutdownNow();}
  System.out.println("{\"independent_checks\":"+checks+",\"failures\":0}");
 }
}
