<?xml version="1.0" encoding="utf-8"?>
<Element xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:noNamespaceSchemaLocation="https://pythonparts.allplan.com/2026/schemas/PythonPart.xsd">
  <Script>
    <Name>USToolbox\Fixtures\HexBoltFixture\HexBoltFixture.py</Name>
    <Title>Hex Bolt Fixture</Title>
    <Version>1.0</Version>
    <ReadLastInput>True</ReadLastInput>
  </Script>
  <Page>
    <Name>Page1</Name>
    <Text>Hex Bolt Parameters</Text>
    <Parameters>

      <Parameter>
        <Name>grp_dimensions</Name>
        <Text>Bolt dimensions</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>A</Name>
            <Text>Diameter (A)</Text>
            <Value>19.05</Value>
            <ValueType>Length</ValueType>
            <MinValue>1.0</MinValue>
            <MaxValue>150.0</MaxValue>
          </Parameter>
          <Parameter>
            <Name>B</Name>
            <Text>Length (B)</Text>
            <Value>50.8</Value>
            <ValueType>Length</ValueType>
            <MinValue>1.0</MinValue>
            <MaxValue>2000.0</MaxValue>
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

      <Parameter>
        <Name>grp_fixture</Name>
        <Text>Fixture properties</Text>
        <ValueType>Expander</ValueType>
        <Visible>output_mode == 1</Visible>
        <Parameters>
          <Parameter>
            <Name>fixture_catalog</Name>
            <Text>Catalog name</Text>
            <Value>HexBolts</Value>
            <ValueType>String</ValueType>
          </Parameter>
          <Parameter>
            <Name>fixture_name</Name>
            <Text>Name</Text>
            <Value>Hex Bolt (A) x (B)</Value>
            <ValueType>String</ValueType>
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
