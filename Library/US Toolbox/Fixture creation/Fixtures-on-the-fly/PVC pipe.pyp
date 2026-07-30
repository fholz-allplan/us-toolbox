<?xml version="1.0" encoding="utf-8"?>
<Element xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:noNamespaceSchemaLocation="https://pythonparts.allplan.com/2026/schemas/PythonPart.xsd">
  <Script>
    <Name>USToolbox\Fixtures\PvcPipeFixture\PvcPipeFixture.py</Name>
    <Title>PVC Pipe Fixture</Title>
    <Version>1.0</Version>
    <ReadLastInput>True</ReadLastInput>
  </Script>
  <Page>
    <Name>Page1</Name>
    <Text>Parameters</Text>
    <Parameters>

      <!-- ================================================================ -->
      <!-- Dimensions group                                                  -->
      <!-- ================================================================ -->
      <Parameter>
        <Name>grp_dimensions</Name>
        <Text>Dimensions</Text>
        <ValueType>Expander</ValueType>
        <Parameters>

          <Parameter>
            <Name>D</Name>
            <Text>Diameter (D)</Text>
            <Value>101.6</Value>
            <ValueType>Length</ValueType>
            <MinValue>1.0</MinValue>
            <MaxValue>3000.0</MaxValue>
          </Parameter>

          <Parameter>
            <Name>diameter_mode</Name>
            <Text>Diameter type</Text>
            <Value>0</Value>
            <ValueType>RadioButtonGroup</ValueType>
            <Parameters>
              <Parameter>
                <Name>outer_diam</Name>
                <Text>Outer diameter</Text>
                <Value>0</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
              <Parameter>
                <Name>inner_diam</Name>
                <Text>Inner diameter</Text>
                <Value>1</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
            </Parameters>
          </Parameter>

          <Parameter>
            <Name>T</Name>
            <Text>Wall thickness (T)</Text>
            <Value>6.096</Value>
            <ValueType>Length</ValueType>
            <MinValue>0.1</MinValue>
            <MaxValue>500.0</MaxValue>
          </Parameter>

          <Parameter>
            <Name>L</Name>
            <Text>Length (L)</Text>
            <Value>152.4</Value>
            <ValueType>Length</ValueType>
            <MinValue>1.0</MinValue>
            <MaxValue>100000.0</MaxValue>
          </Parameter>


          <!-- Hidden parameter — tracks previous D value to detect changes -->
          <Parameter>
            <Name>prev_D</Name>
            <Text>prev_D</Text>
            <Value>101.6</Value>
            <ValueType>Length</ValueType>
            <Visible>False</Visible>
          </Parameter>

        </Parameters>
      </Parameter>

      <!-- ================================================================ -->
      <!-- Orientation group                                                 -->
      <!-- ================================================================ -->
      <Parameter>
        <Name>grp_orientation</Name>
        <Text>Orientation</Text>
        <ValueType>Expander</ValueType>
        <Parameters>

          <Parameter>
            <Name>orientation</Name>
            <Text>Orientation</Text>
            <Value>0</Value>
            <ValueType>RadioButtonGroup</ValueType>
            <Parameters>
              <Parameter>
                <Name>orient_horiz</Name>
                <Text>Horizontal</Text>
                <Value>0</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
              <Parameter>
                <Name>orient_vert</Name>
                <Text>Vertical</Text>
                <Value>1</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
            </Parameters>
          </Parameter>

        </Parameters>
      </Parameter>

      <!-- ================================================================ -->
      <!-- Knockout group                                                    -->
      <!-- ================================================================ -->
      <Parameter>
        <Name>grp_knockout</Name>
        <Text>Knockout</Text>
        <ValueType>Expander</ValueType>
        <Parameters>

          <Parameter>
            <Name>create_knockout</Name>
            <Text>Create knockout</Text>
            <Value>0</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>

          <Parameter>
            <Name>knockout_depth</Name>
            <Text>Depth (K)</Text>
            <Value>25.4</Value>
            <ValueType>Length</ValueType>
            <MinValue>0.0</MinValue>
            <MaxValue>100000.0</MaxValue>
            <Visible>create_knockout == 1</Visible>
          </Parameter>

          <Parameter>
            <Name>show_knockout_2d</Name>
            <Text>Show in 2D symbol</Text>
            <Value>1</Value>
            <ValueType>CheckBox</ValueType>
            <Visible>create_knockout == 1</Visible>
          </Parameter>

        </Parameters>
      </Parameter>

      <!-- ================================================================ -->
      <!-- Output group                                                      -->
      <!-- ================================================================ -->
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

      <!-- ================================================================ -->
      <!-- Fixture properties group (visible only in fixture mode)          -->
      <!-- ================================================================ -->
      <Parameter>
        <Name>grp_fixture</Name>
        <Text>Fixture properties</Text>
        <ValueType>Expander</ValueType>
        <Visible>output_mode == 1</Visible>
        <Parameters>

          <Parameter>
            <Name>fixture_catalog</Name>
            <Text>Catalog name</Text>
            <Value>PVC Pipe</Value>
            <ValueType>String</ValueType>
          </Parameter>

          <Parameter>
            <Name>fixture_name</Name>
            <Text>Name</Text>
            <Value>PVC Pipe (D) x (L) Long</Value>
            <ValueType>String</ValueType>
          </Parameter>

          <Parameter>
            <Name>material</Name>
            <Text>Material</Text>
            <Value>PVC</Value>
            <ValueType>String</ValueType>
          </Parameter>

          <Parameter>
            <Name>create_void</Name>
            <Text>Create void element</Text>
            <Value>False</Value>
            <ValueType>CheckBox</ValueType>
            <Visible>output_mode == 1</Visible>
          </Parameter>

        </Parameters>
      </Parameter>

      <!-- ================================================================ -->
      <!-- Options group                                                     -->
      <!-- ================================================================ -->
      <Parameter>
        <Name>grp_options</Name>
        <Text>Options</Text>
        <ValueType>Expander</ValueType>
        <Parameters>

          <Parameter>
            <Name>line_color</Name>
            <Text>Line colour</Text>
            <Value>31</Value>
            <ValueType>Color</ValueType>
          </Parameter>

        </Parameters>
      </Parameter>

    </Parameters>
  </Page>
</Element>
