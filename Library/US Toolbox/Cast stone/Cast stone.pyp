<?xml version="1.0" encoding="utf-8"?>
<Element xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="https://pythonparts.allplan.com/2026/schemas/PythonPart.xsd">
  <Script>
    <Name>USToolbox\CastStone\CastStone.py</Name>
    <Title>Cast Stone</Title>
    <Version>1.0</Version>
    <ReadLastInput>True</ReadLastInput>
  </Script>

  <Page>
    <Name>Page1</Name>
    <Text>Cast stone</Text>
    <Parameters>

      <!-- ═══════════════════════════════════════ Element ══ -->
      <Parameter>
        <Name>grp_element</Name>
        <Text>Element</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>panel_type</Name>
            <Text>Panel type</Text>
            <Value>PANEL</Value>
            <ValueList>PANEL|SILL|BAND|HEADER|KEYSTONE</ValueList>
            <ValueType>StringComboBox</ValueType>
          </Parameter>
          <Parameter>
            <Name>thickness</Name>
            <Text>Thickness (T)</Text>
            <Value>101.6</Value>
            <ValueType>Length</ValueType>
            <MinValue>1</MinValue>
          </Parameter>
          <Parameter>
            <Name>flip_direction</Name>
            <Text>Flip extrusion direction</Text>
            <Value>0</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>
        </Parameters>
      </Parameter>

      <!-- ════════════════════════════════════════ Outline ══ -->
      <Parameter>
        <Name>grp_outline</Name>
        <Text>Outline input</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>outline_shape</Name>
            <Text>Shape</Text>
            <Value>0</Value>
            <ValueType>RadioButtonGroup</ValueType>
            <Parameters>
              <Parameter>
                <Name>outline_shape_polygon</Name>
                <Text>Polygon</Text>
                <Value>0</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
              <Parameter>
                <Name>outline_shape_rect</Name>
                <Text>Rectangle (2 corners)</Text>
                <Value>1</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
            </Parameters>
          </Parameter>
          <Parameter>
            <Name>segment_mode</Name>
            <Text>Segment type</Text>
            <Value>0</Value>
            <ValueType>RadioButtonGroup</ValueType>
            <Visible>outline_shape == 0</Visible>
            <Parameters>
              <Parameter>
                <Name>segment_mode_line</Name>
                <Text>Line</Text>
                <Value>0</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
              <Parameter>
                <Name>segment_mode_arc</Name>
                <Text>Arc (3 points)</Text>
                <Value>1</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
              <Parameter>
                <Name>segment_mode_arc_once</Name>
                <Text>Arc (next edge only)</Text>
                <Value>2</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
            </Parameters>
          </Parameter>
          <Parameter>
            <Name>undo_row</Name>
            <Text>Last point</Text>
            <ValueType>Row</ValueType>
            <Visible>outline_shape == 0</Visible>
            <Parameters>
              <Parameter>
                <Name>undo_button</Name>
                <Text>Undo</Text>
                <EventId>1001</EventId>
                <ValueType>Button</ValueType>
              </Parameter>
            </Parameters>
          </Parameter>
        </Parameters>
      </Parameter>

      <!-- ══════════════════════════════════════ Arc radii ══ -->
      <Parameter>
        <Name>grp_arc_radii</Name>
        <Text>Arc radii</Text>
        <ValueType>Expander</ValueType>
        <Visible>arc_count &gt; 0</Visible>
        <Parameters>
          <Parameter>
            <Name>arc_radii</Name>
            <Text>Arc radius</Text>
            <TextDyn>"Arc " + str($list_row + 1) + " radius"</TextDyn>
            <Value>[]</Value>
            <ValueType>Length</ValueType>
            <MinValue>1</MinValue>
            <Dimensions>arc_count</Dimensions>
          </Parameter>
        </Parameters>
      </Parameter>

      <!-- ════════════════════════════════════════ Reveals ══ -->
      <Parameter>
        <Name>grp_reveals</Name>
        <Text>Reveals</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>reveal_top</Name>
            <Text>Reveal on top faces</Text>
            <Value>0</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>
          <Parameter>
            <Name>reveal_bottom</Name>
            <Text>Reveal on bottom faces</Text>
            <Value>0</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>
          <Parameter>
            <Name>reveal_holdback_start</Name>
            <Text>Hold back start (A)</Text>
            <Value>50.8</Value>
            <ValueType>Length</ValueType>
            <MinValue>0</MinValue>
            <Visible>reveal_top == 1 or reveal_bottom == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>reveal_holdback_end</Name>
            <Text>Hold back end (B)</Text>
            <Value>50.8</Value>
            <ValueType>Length</ValueType>
            <MinValue>0</MinValue>
            <Visible>reveal_top == 1 or reveal_bottom == 1</Visible>
          </Parameter>
        </Parameters>
      </Parameter>

      <!-- ═════════════════════════════════════════ Lifter ══ -->
      <Parameter>
        <Name>grp_lifter</Name>
        <Text>Lifting insert</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>lifting_insert</Name>
            <Text>Lifting insert</Text>
            <Value>1</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>
          <Parameter>
            <Name>fixture_path</Name>
            <Text>Lifter fixture (.pfx)</Text>
            <Value></Value>
            <ValueType>String</ValueType>
            <ValueDialog>FixtureDialog</ValueDialog>
            <Visible>lifting_insert == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>fixture_holdback</Name>
            <Text>Recess hold back (C)</Text>
            <Value>76.2</Value>
            <ValueType>Length</ValueType>
            <MinValue>0</MinValue>
            <Visible>lifting_insert == 1 and reveal_top == 1</Visible>
          </Parameter>
        </Parameters>
      </Parameter>

      <!-- ════════════════════════════════════ Dowel holes ══ -->
      <Parameter>
        <Name>grp_dowels</Name>
        <Text>Dowel holes</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>dowel_row</Name>
            <Text>Faces</Text>
            <ValueType>Row</ValueType>
            <Parameters>
              <Parameter>
                <Name>dowel_lbl_t</Name>
                <Text></Text>
                <Value>T</Value>
                <ValueType>Text</ValueType>
              </Parameter>
              <Parameter>
                <Name>dowel_top</Name>
                <Text>Top faces</Text>
                <Value>0</Value>
                <ValueType>CheckBox</ValueType>
              </Parameter>
              <Parameter>
                <Name>dowel_lbl_b</Name>
                <Text></Text>
                <Value>B</Value>
                <ValueType>Text</ValueType>
              </Parameter>
              <Parameter>
                <Name>dowel_bottom</Name>
                <Text>Bottom faces</Text>
                <Value>0</Value>
                <ValueType>CheckBox</ValueType>
              </Parameter>
              <Parameter>
                <Name>dowel_lbl_l</Name>
                <Text></Text>
                <Value>L</Value>
                <ValueType>Text</ValueType>
              </Parameter>
              <Parameter>
                <Name>dowel_left</Name>
                <Text>Left faces</Text>
                <Value>0</Value>
                <ValueType>CheckBox</ValueType>
              </Parameter>
              <Parameter>
                <Name>dowel_lbl_r</Name>
                <Text></Text>
                <Value>R</Value>
                <ValueType>Text</ValueType>
              </Parameter>
              <Parameter>
                <Name>dowel_right</Name>
                <Text>Right faces</Text>
                <Value>0</Value>
                <ValueType>CheckBox</ValueType>
              </Parameter>
            </Parameters>
          </Parameter>
        </Parameters>
      </Parameter>

      <!-- ═══════════════════════════════════════ Chamfers ══ -->
      <Parameter>
        <Name>grp_chamfers</Name>
        <Text>Chamfers</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>chamfer_header</Name>
            <Text> </Text>
            <ValueType>Row</ValueType>
            <Parameters>
              <Parameter>
                <Name>chamfer_hdr_depth</Name>
                <Value>Depth</Value>
                <ValueType>Text</ValueType>
              </Parameter>
              <Parameter>
                <Name>chamfer_hdr_height</Name>
                <Value>Height</Value>
                <ValueType>Text</ValueType>
              </Parameter>
            </Parameters>
          </Parameter>
          <Parameter>
            <Name>chamfer_front_top_row</Name>
            <Text>Front top</Text>
            <ValueType>Row</ValueType>
            <Parameters>
              <Parameter>
                <Name>chamfer_front_top_depth</Name>
                <Value>0</Value>
                <ValueType>Length</ValueType>
                <MinValue>0</MinValue>
              </Parameter>
              <Parameter>
                <Name>chamfer_front_top_height</Name>
                <Value>0</Value>
                <ValueType>Length</ValueType>
                <MinValue>0</MinValue>
              </Parameter>
            </Parameters>
          </Parameter>
          <Parameter>
            <Name>chamfer_back_top_row</Name>
            <Text>Back top</Text>
            <ValueType>Row</ValueType>
            <Parameters>
              <Parameter>
                <Name>chamfer_back_top_depth</Name>
                <Value>0</Value>
                <ValueType>Length</ValueType>
                <MinValue>0</MinValue>
              </Parameter>
              <Parameter>
                <Name>chamfer_back_top_height</Name>
                <Value>0</Value>
                <ValueType>Length</ValueType>
                <MinValue>0</MinValue>
              </Parameter>
            </Parameters>
          </Parameter>
          <Parameter>
            <Name>chamfer_front_bottom_row</Name>
            <Text>Front bottom</Text>
            <ValueType>Row</ValueType>
            <Parameters>
              <Parameter>
                <Name>chamfer_front_bottom_depth</Name>
                <Value>0</Value>
                <ValueType>Length</ValueType>
                <MinValue>0</MinValue>
              </Parameter>
              <Parameter>
                <Name>chamfer_front_bottom_height</Name>
                <Value>0</Value>
                <ValueType>Length</ValueType>
                <MinValue>0</MinValue>
              </Parameter>
            </Parameters>
          </Parameter>
          <Parameter>
            <Name>chamfer_back_bottom_row</Name>
            <Text>Back bottom</Text>
            <ValueType>Row</ValueType>
            <Parameters>
              <Parameter>
                <Name>chamfer_back_bottom_depth</Name>
                <Value>0</Value>
                <ValueType>Length</ValueType>
                <MinValue>0</MinValue>
              </Parameter>
              <Parameter>
                <Name>chamfer_back_bottom_height</Name>
                <Value>0</Value>
                <ValueType>Length</ValueType>
                <MinValue>0</MinValue>
              </Parameter>
            </Parameters>
          </Parameter>
        </Parameters>
      </Parameter>

      <!-- ═════════════════════════════════════════ Status ══ -->
      <Parameter>
        <Name>status_info</Name>
        <Text>Status</Text>
        <Value></Value>
        <ValueType>String</ValueType>
        <Enable>False</Enable>
      </Parameter>

    </Parameters>
  </Page>

  <Page>
    <Name>Page2</Name>
    <Text>Settings</Text>
    <Parameters>
      <Parameter>
        <Name>face_angle</Name>
        <Text>Top/bottom face angle limit</Text>
        <Value>15</Value>
        <ValueType>Angle</ValueType>
        <MinValue>0.1</MinValue>
        <MaxValue>89.9</MaxValue>
      </Parameter>
      <Parameter>
        <Name>reveal_width</Name>
        <Text>Reveal width (W)</Text>
        <Value>19.05</Value>
        <ValueType>Length</ValueType>
        <MinValue>1</MinValue>
      </Parameter>
      <Parameter>
        <Name>reveal_depth</Name>
        <Text>Reveal depth (D)</Text>
        <Value>12.7</Value>
        <ValueType>Length</ValueType>
        <MinValue>1</MinValue>
      </Parameter>
      <Parameter>
        <Name>grp_dowel_settings</Name>
        <Text>Dowel holes</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>dowel_diameter</Name>
            <Text>Diameter</Text>
            <Value>19.05</Value>
            <ValueType>Length</ValueType>
            <MinValue>1</MinValue>
          </Parameter>
          <Parameter>
            <Name>dowel_depth</Name>
            <Text>Depth</Text>
            <Value>63.5</Value>
            <ValueType>Length</ValueType>
            <MinValue>1</MinValue>
          </Parameter>
          <Parameter>
            <Name>dowel_offset</Name>
            <Text>Distance from back</Text>
            <Value>50.8</Value>
            <ValueType>Length</ValueType>
            <MinValue>0</MinValue>
          </Parameter>
        </Parameters>
      </Parameter>
    </Parameters>
  </Page>

  <Page>
    <Name>__HiddenPage__</Name>
    <Text></Text>
    <Parameters>
      <Parameter>
        <Name>input_mode</Name>
        <Text></Text>
        <Value>0</Value>
        <ValueType>Integer</ValueType>
      </Parameter>
      <Parameter>
        <Name>arc_count</Name>
        <Text></Text>
        <Value>0</Value>
        <ValueType>Integer</ValueType>
      </Parameter>
      <Parameter>
        <Name>wall_frame</Name>
        <Text></Text>
        <Value></Value>
        <ValueType>Polyline3D</ValueType>
      </Parameter>
      <Parameter>
        <Name>outline_vertices</Name>
        <Text></Text>
        <Value></Value>
        <ValueType>Polyline3D</ValueType>
      </Parameter>
      <Parameter>
        <Name>outline_throughs</Name>
        <Text></Text>
        <Value></Value>
        <ValueType>Polyline3D</ValueType>
      </Parameter>
      <Parameter>
        <Name>outline_is_arc</Name>
        <Text></Text>
        <Value></Value>
        <ValueType>String</ValueType>
      </Parameter>
    </Parameters>
  </Page>
</Element>
