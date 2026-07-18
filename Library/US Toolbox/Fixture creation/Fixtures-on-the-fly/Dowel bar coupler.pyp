<?xml version="1.0" encoding="utf-8"?>
<Element xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:noNamespaceSchemaLocation="https://pythonparts.allplan.com/2026/schemas/PythonPart.xsd">
  <Script>
    <Name>USToolbox\Fixtures\DowelBarCoupler\DowelBarCoupler.py</Name>
    <Title>Dowel Bar Coupler</Title>
    <Version>1.0</Version>
    <ReadLastInput>True</ReadLastInput>
  </Script>
  <Page>
    <Name>Page1</Name>
    <Text>Dowel Bar Coupler Parameters</Text>
    <Parameters>

      <Parameter>
        <Name>grp_bar</Name>
        <Text>Bar</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>bar_size</Name>
            <Text>Bar size (S)</Text>
            <Value>#6</Value>
            <ValueType>StringComboBox</ValueType>
            <ValueList>#3|#4|#5|#6|#7|#8|#9|#10|#11</ValueList>
          </Parameter>
          <Parameter>
            <Name>length</Name>
            <Text>Length (L)</Text>
            <Value>152.4</Value>
            <ValueType>Length</ValueType>
            <MinValue>1.0</MinValue>
            <MaxValue>5000.0</MaxValue>
          </Parameter>
          <Parameter>
            <Name>hook</Name>
            <Text>Hook length (H)</Text>
            <Value>304.8</Value>
            <ValueType>Length</ValueType>
            <MinValue>-5000.0</MinValue>
            <MaxValue>5000.0</MaxValue>
          </Parameter>
          <Parameter>
            <Name>return_length</Name>
            <Text>Return length (R)</Text>
            <Value>0</Value>
            <ValueType>Length</ValueType>
            <MinValue>-5000.0</MinValue>
            <MaxValue>5000.0</MaxValue>
          </Parameter>
        </Parameters>
      </Parameter>

      <Parameter>
        <Name>grp_couplers</Name>
        <Text>Couplers</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>coupler_start</Name>
            <Text>Start coupler</Text>
            <Value>female</Value>
            <ValueType>RadioButtonGroup</ValueType>
            <Parameters>
              <Parameter>
                <Name>coupler_start_none</Name>
                <Text>None</Text>
                <Value>none</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
              <Parameter>
                <Name>coupler_start_male</Name>
                <Text>Male</Text>
                <Value>male</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
              <Parameter>
                <Name>coupler_start_female</Name>
                <Text>Female</Text>
                <Value>female</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
            </Parameters>
          </Parameter>
          <Parameter>
            <Name>coupler_end</Name>
            <Text>End coupler</Text>
            <Value>male</Value>
            <ValueType>RadioButtonGroup</ValueType>
            <Parameters>
              <Parameter>
                <Name>coupler_end_none</Name>
                <Text>None</Text>
                <Value>none</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
              <Parameter>
                <Name>coupler_end_male</Name>
                <Text>Male</Text>
                <Value>male</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
              <Parameter>
                <Name>coupler_end_female</Name>
                <Text>Female</Text>
                <Value>female</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
            </Parameters>
          </Parameter>
        </Parameters>
      </Parameter>

      <Parameter>
        <Name>grp_output</Name>
        <Text>Output</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>output_mode</Name>
            <Text>Create as</Text>
            <Value>1</Value>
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

      <Parameter>
        <Name>grp_fixture</Name>
        <Text>Fixture properties</Text>
        <ValueType>Expander</ValueType>
        <Visible>output_mode == 1</Visible>
        <Parameters>
          <Parameter>
            <Name>fixture_catalog</Name>
            <Text>Catalog name</Text>
            <Value>DowelBarCoupler</Value>
            <ValueType>String</ValueType>
          </Parameter>
          <Parameter>
            <Name>fixture_name</Name>
            <Text>Name</Text>
            <Value>(S) x (L) x (H) x (R)</Value>
            <ValueType>String</ValueType>
          </Parameter>
          <Parameter>
            <Name>name_format</Name>
            <Text>Name dimension format</Text>
            <Value>in</Value>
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
              <Parameter>
                <Name>name_format_mm</Name>
                <Text>Millimetres (1219 mm)</Text>
                <Value>mm</Value>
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
        </Parameters>
      </Parameter>

    </Parameters>
  </Page>
</Element>
