package benchmark;
import java.math.BigDecimal;
import java.util.concurrent.TimeUnit;
import org.openjdk.jmh.annotations.*;

@State(Scope.Thread)
@BenchmarkMode(Mode.AverageTime)
@OutputTimeUnit(TimeUnit.NANOSECONDS)
@Warmup(iterations=3,time=1)
@Measurement(iterations=5,time=1)
@Fork(2)
public class ParserBenchmark {
 @Param({"baseline","optimized","original"}) public String implementation;
 private String[] values;
 private char[][] chars; private String[] padded;
 private int cursor;
 interface D { double parse(String s); }
 interface B { BigDecimal parse(String s); }
 interface C { BigDecimal parse(char[] s); }
 interface S { BigDecimal parse(String s,int offset,int length); }
 private D d; private B b; private C c; private S slice;
 @Setup public void setup(){
  values=new String[]{"123.456","-0.00000000125","1.234567890123456789e12","0","9.99999999999999999999999e-80","-42.5000","3141592653589793.2384626","2.2250738585072014e-308"};
  chars=new char[values.length][];padded=new String[values.length];for(int i=0;i<values.length;i++){chars[i]=values[i].toCharArray();padded[i]="!"+values[i]+"?";}
  if(implementation.equals("baseline")){
   d=benchmark.baseline.DoubleParserRE::parseDouble;b=benchmark.baseline.DecimalParserRE::parseBigDecimal;c=benchmark.baseline.DecimalParserRE::parseBigDecimal;slice=benchmark.baseline.DecimalParserRE::parseBigDecimal;
  }else if(implementation.equals("optimized")){
   d=org.kimble365.reader.re.numbers.DoubleParserRE::parseDouble;b=org.kimble365.reader.re.numbers.DecimalParserRE::parseBigDecimal;c=org.kimble365.reader.re.numbers.DecimalParserRE::parseBigDecimal;slice=org.kimble365.reader.re.numbers.DecimalParserRE::parseBigDecimal;
  }else{
   d=com.fasterxml.jackson.core.io.doubleparser.JavaDoubleParser::parseDouble;b=com.fasterxml.jackson.core.io.doubleparser.JavaBigDecimalParser::parseBigDecimal;c=com.fasterxml.jackson.core.io.doubleparser.JavaBigDecimalParser::parseBigDecimal;slice=com.fasterxml.jackson.core.io.doubleparser.JavaBigDecimalParser::parseBigDecimal;
  }
 }
 @Benchmark public double doubleString(){return d.parse(values[(cursor++)&7]);}
 @Benchmark public BigDecimal decimalString(){return b.parse(values[(cursor++)&7]);}
 @Benchmark public BigDecimal decimalChars(){return c.parse(chars[(cursor++)&7]);}
 @Benchmark public BigDecimal decimalSlice(){String s=padded[(cursor++)&7];return slice.parse(s,1,s.length()-2);}
}
