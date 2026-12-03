import java.nio.file.Path;
import java.io.IOException;
import java.nio.file.Files;
import java.io.BufferedReader;
import java.util.Arrays;

public class Day2 {

    public static int[] getIntArrForDimensions(String dimensions){
        String[] lwh = dimensions.split("x");
        int[] intArr = {Integer.parseInt(lwh[0]),
                        Integer.parseInt(lwh[1]),
                        Integer.parseInt(lwh[2])};
        Arrays.sort(intArr);
        return intArr;
    }

    public static int getWrappingPaper(int[] lwh){
        int sa = 2*(lwh[0]*lwh[1] + lwh[1]*lwh[2] + lwh[2]*lwh[0]);
        return sa + (lwh[0]*lwh[1]);
    }

    public static int getRibbonLen(int lwh[]){
        return (lwh[0]*lwh[1]*lwh[2])+(2*(lwh[0]+lwh[1]));
    }
    
    public static void main(String[] args) throws IOException {
        String line;
        int totalRibbonLen = 0;
        int totalWrappingPaper = 0;
        
        try (BufferedReader reader = Files.newBufferedReader(Path.of("input.txt"))) {
            while ((line = reader.readLine()) != null) {
                int[] dimentions = getIntArrForDimensions(line);
                totalRibbonLen+= getRibbonLen(dimentions);
                totalWrappingPaper+= getWrappingPaper(dimentions);
            }
        }
        System.out.println("Total Wrapping Paper = "+totalWrappingPaper);
        System.out.println("Total Ribbon Len = "+totalRibbonLen);
    }


}