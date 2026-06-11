<?xml version="1.0" encoding="utf-8"?>
<Element xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:noNamespaceSchemaLocation="https://pythonparts.allplan.com/2026/schemas/PythonPart.xsd">
  <Script>
    <Name>USToolbox\Fixtures\RectangularHatchFixture\RectangularHatchFixture.py</Name>
    <Title>Rectangular Hatch Fixture</Title>
    <Version>1.3</Version>
    <ReadLastInput>True</ReadLastInput>
  </Script>

  <!--
    Default values (imperial → mm):
      Length  4'    = 1219.2 mm    Width   3'    =  914.4 mm
      Height  6"    =  152.4 mm    Lip1 d  3"    =   76.2 mm
      Lip1 w  1"    =   25.4 mm    Lip2 d  1.5"  =   38.1 mm
      Lip2 w  1"    =   25.4 mm    Doors   double
      Handle diam  1/2" = 12.7 mm  Handle len  5"   = 127.0 mm
      Handle ht    2.5" = 63.5 mm  Handle off  4"   = 101.6 mm
  -->

  <Page>
    <Name>Page1</Name>
    <Text>Hatch Parameters</Text>
    <Parameters>

      <!-- ============================================================ -->
      <!-- Dimensions                                                    -->
      <!-- ============================================================ -->
      <Parameter>
        <Name>grp_dimensions</Name>
        <Text>Dimensions</Text>
        <ValueType>Expander</ValueType>
        <Parameters>

          <Parameter>
            <Name>A</Name>
            <Text>Length (L)</Text>
            <Value>1219.2</Value>
            <ValueType>Length</ValueType>
            <MinValue>1.0</MinValue>
            <MaxValue>10000.0</MaxValue>
          </Parameter>

          <Parameter>
            <Name>B</Name>
            <Text>Width (W)</Text>
            <Value>914.4</Value>
            <ValueType>Length</ValueType>
            <MinValue>1.0</MinValue>
            <MaxValue>10000.0</MaxValue>
          </Parameter>

          <Parameter>
            <Name>C</Name>
            <Text>Height (H)</Text>
            <Value>152.4</Value>
            <ValueType>Length</ValueType>
            <MinValue>1.0</MinValue>
            <MaxValue>2000.0</MaxValue>
          </Parameter>

          <Parameter>
            <Name>lip_count</Name>
            <Text>Lips</Text>
            <Value>2</Value>
            <ValueType>RadioButtonGroup</ValueType>
            <Parameters>
              <Parameter>
                <Name>lip_count_none</Name>
                <Text>None</Text>
                <Value>0</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
              <Parameter>
                <Name>lip_count_one</Name>
                <Text>One lip</Text>
                <Value>1</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
              <Parameter>
                <Name>lip_count_two</Name>
                <Text>Two lips</Text>
                <Value>2</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
            </Parameters>
          </Parameter>

          <Parameter>
            <Name>lip1_depth</Name>
            <Text>Lip 1 depth</Text>
            <Value>76.2</Value>
            <ValueType>Length</ValueType>
            <MinValue>0.1</MinValue>
            <MaxValue>2000.0</MaxValue>
            <Visible>lip_count &gt;= 1</Visible>
          </Parameter>

          <Parameter>
            <Name>lip1_width</Name>
            <Text>Lip 1 width</Text>
            <Value>25.4</Value>
            <ValueType>Length</ValueType>
            <MinValue>0.1</MinValue>
            <MaxValue>2000.0</MaxValue>
            <Visible>lip_count &gt;= 1</Visible>
          </Parameter>

          <Parameter>
            <Name>lip2_depth</Name>
            <Text>Lip 2 depth</Text>
            <Value>38.1</Value>
            <ValueType>Length</ValueType>
            <MinValue>0.1</MinValue>
            <MaxValue>2000.0</MaxValue>
            <Visible>lip_count == 2</Visible>
          </Parameter>

          <Parameter>
            <Name>lip2_width</Name>
            <Text>Lip 2 width</Text>
            <Value>25.4</Value>
            <ValueType>Length</ValueType>
            <MinValue>0.1</MinValue>
            <MaxValue>2000.0</MaxValue>
            <Visible>lip_count == 2</Visible>
          </Parameter>

        </Parameters>
      </Parameter>

      <!-- ============================================================ -->
      <!-- Doors                                                         -->
      <!-- ============================================================ -->
      <Parameter>
        <Name>grp_doors</Name>
        <Text>Doors</Text>
        <ValueType>Expander</ValueType>
        <Parameters>

          <Parameter>
            <Name>door_count</Name>
            <Text>Doors</Text>
            <Value>2</Value>
            <ValueType>RadioButtonGroup</ValueType>
            <Parameters>
              <Parameter>
                <Name>door_count_none</Name>
                <Text>None</Text>
                <Value>0</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
              <Parameter>
                <Name>door_count_single</Name>
                <Text>Single door</Text>
                <Value>1</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
              <Parameter>
                <Name>door_count_double</Name>
                <Text>Double doors</Text>
                <Value>2</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
            </Parameters>
          </Parameter>

          <Parameter>
            <Name>handle_diameter</Name>
            <Text>Handle diameter</Text>
            <Value>12.7</Value>
            <ValueType>Length</ValueType>
            <MinValue>1.0</MinValue>
            <MaxValue>200.0</MaxValue>
            <Visible>door_count &gt;= 1</Visible>
          </Parameter>

          <Parameter>
            <Name>handle_length</Name>
            <Text>Handle length</Text>
            <Value>127.0</Value>
            <ValueType>Length</ValueType>
            <MinValue>1.0</MinValue>
            <MaxValue>2000.0</MaxValue>
            <Visible>door_count &gt;= 1</Visible>
          </Parameter>

          <Parameter>
            <Name>handle_height</Name>
            <Text>Handle height</Text>
            <Value>63.5</Value>
            <ValueType>Length</ValueType>
            <MinValue>1.0</MinValue>
            <MaxValue>500.0</MaxValue>
            <Visible>door_count &gt;= 1</Visible>
          </Parameter>

          <Parameter>
            <Name>handle_offset</Name>
            <Text>Handle offset (from end)</Text>
            <Value>101.6</Value>
            <ValueType>Length</ValueType>
            <MinValue>0.0</MinValue>
            <MaxValue>5000.0</MaxValue>
            <Visible>door_count &gt;= 1</Visible>
          </Parameter>

        </Parameters>
      </Parameter>

      <!-- ============================================================ -->
      <!-- Output                                                        -->
      <!-- ============================================================ -->
      <Parameter>
        <Name>grp_output</Name>
        <Text>Output</Text>
        <ValueType>Expander</ValueType>
        <Parameters>

          <Parameter>
            <Name>output_mode</Name>
            <Text>Create as</Text>
            <Value>0</Value>
            <ValueType>RadioButtonGroup</ValueType>
            <Parameters>
              <Parameter>
                <Name>output_mode_elements</Name>
                <Text>Elements</Text>
                <Value>0</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
              <Parameter>
                <Name>output_mode_fixture</Name>
                <Text>Fixture</Text>
                <Value>1</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
            </Parameters>
          </Parameter>

        </Parameters>
      </Parameter>

      <!-- ============================================================ -->
      <!-- Fixture properties (fixture mode only)                        -->
      <!-- ============================================================ -->
      <Parameter>
        <Name>grp_fixture</Name>
        <Text>Fixture properties</Text>
        <ValueType>Expander</ValueType>
        <Visible>output_mode == 1</Visible>
        <Parameters>

          <Parameter>
            <Name>fixture_catalog</Name>
            <Text>Catalog name</Text>
            <Value>HatchFixtures</Value>
            <ValueType>String</ValueType>
          </Parameter>

          <Parameter>
            <Name>fixture_name</Name>
            <Text>Name</Text>
            <Value>Hatch (W) x (L)</Value>
            <ValueType>String</ValueType>
          </Parameter>

          <Parameter>
            <Name>name_format</Name>
            <Text>Name dimension format</Text>
            <Value>ft_in</Value>
            <ValueType>RadioButtonGroup</ValueType>
            <Parameters>
              <Parameter>
                <Name>name_format_ftin</Name>
                <Text>Feet-inches (4'-0")</Text>
                <Value>ft_in</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
              <Parameter>
                <Name>name_format_in</Name>
                <Text>Inches only (48")</Text>
                <Value>in</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
            </Parameters>
          </Parameter>

          <Parameter>
            <Name>material</Name>
            <Text>Material</Text>
            <Value></Value>
            <ValueType>String</ValueType>
          </Parameter>

        </Parameters>
      </Parameter>

      <!-- ============================================================ -->
      <!-- Options                                                       -->
      <!-- ============================================================ -->
      <Parameter>
        <Name>grp_options</Name>
        <Text>Options</Text>
        <ValueType>Expander</ValueType>
        <Parameters>

          <Parameter>
            <Name>line_color</Name>
            <Text>Line colour</Text>
            <Value>16</Value>
            <ValueType>Color</ValueType>
          </Parameter>

          <Parameter>
            <Name>show_lip_edges</Name>
            <Text>Show lip edges</Text>
            <Value>0</Value>
            <ValueType>CheckBox</ValueType>
            <Visible>lip_count &gt;= 1</Visible>
          </Parameter>

        </Parameters>
      </Parameter>

    </Parameters>
  </Page>
</Element>
