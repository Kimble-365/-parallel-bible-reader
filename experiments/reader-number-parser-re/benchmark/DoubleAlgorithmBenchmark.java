package benchmark;
import java.util.concurrent.TimeUnit;
import org.openjdk.jmh.annotations.*;

@State(Scope.Thread) @BenchmarkMode(Mode.AverageTime) @OutputTimeUnit(TimeUnit.NANOSECONDS)
@Warmup(iterations=3,time=1) @Measurement(iterations=5,time=1) @Fork(2)
public class DoubleAlgorithmBenchmark {
 @Param({"baseline","optimized","original"}) public String implementation;
 @Param({"short","mixed","hard"}) public String workload;
 private String[] values; private char[][] chars; private int cursor;
 interface D { double parse(String s); } interface C {double parse(char[] s);}
 private D d; private C c;
 @Setup public void setup(){
  if(workload.equals("short"))values=new String[]{"0","1","42","-17","123.456","3.14159265358979","-0.125","1e10"};
  else if(workload.equals("mixed"))values=new String[]{"123.456","-0.00000000125","1.234567890123456789e12","0","9.99999999999999999999999e-80","-42.5000","3141592653589793.2384626","2.2250738585072014e-308"};
  else values=new String[]{"1.7976931348623157e308","4.9406564584124654e-324","9007199254740993","1.00000000000000011102230246251565404236316680908203125","0x1.fffffffffffffp1023","NaN","  -12.345  ","2.2250738585072014e-308"};
  chars=new char[values.length][];for(int i=0;i<values.length;i++)chars[i]=values[i].toCharArray();
  if(implementation.equals("baseline")){d=benchmark.baseline.DoubleParserRE::parseDouble;c=benchmark.baseline.DoubleParserRE::parseDouble;}
  else if(implementation.equals("optimized")){d=org.kimble365.reader.re.numbers.DoubleParserRE::parseDouble;c=org.kimble365.reader.re.numbers.DoubleParserRE::parseDouble;}
  else{d=com.fasterxml.jackson.core.io.doubleparser.JavaDoubleParser::parseDouble;c=com.fasterxml.jackson.core.io.doubleparser.JavaDoubleParser::parseDouble;}
 }
 @Benchmark public double strings(){return d.parse(values[(cursor++)&7]);}
 @Benchmark public double characters(){return c.parse(chars[(cursor++)&7]);}
}
